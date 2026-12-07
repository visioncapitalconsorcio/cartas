#!/usr/bin/env python3
"""
Coletor do segundo fornecedor de cartas ("F2").

Nome, endereço e login do fornecedor ficam fora do código, nos Secrets do
GitHub: F2_URL (endereço base, ex. https://site.com.br), F2_EMAIL e F2_SENHA.
O script entra na área do parceiro e lê a lista de cotas em JSON
(`dados` = [{codigo, administradora, finalidade, credito, entrada, prazo,
parcela, taxa_transferencia, ...}]).

Saída no mesmo formato do cotas.json do primeiro fornecedor. O `codigo` do
fornecedor NÃO sai daqui: no lugar entra um código Vision estável.

Uso: F2_URL=... F2_EMAIL=... F2_SENHA=... python3 coletor_f2.py
     python3 coletor_f2.py --json salvo.json   (testar sem login)
"""
import argparse, hashlib, http.cookiejar, json, os, sys, time
import urllib.parse, urllib.request

BASE = os.environ.get("F2_URL", "").strip().rstrip("/")
LOGIN = BASE + "/pages/area_do_parceiro/api/login.php"
LISTA = BASE + "/pages/cotas2026/api/listar_cotas.php"
PAGINA = BASE + "/pages/cotas2026/"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")

# saída UTF-8 mesmo quando o console é cp1252 (mesma lição do rodar.py)
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def codigo_f2(c):
    """Código Vision estável para a mesma cota."""
    base = (f'f2|{c["seg"]}|{c["credito"]}|{c["entrada"]}|'
            f'{c["adm"].strip().lower()}|{c["parcelas"]}|{c["valorParcela"]}')
    n = int.from_bytes(hashlib.sha1(base.encode()).digest()[:4], "big")
    alfabeto = "ACDEFGHJKLMNPQRTUVWXY3479"
    sufixo = "".join(alfabeto[(n >> (5 * i)) % len(alfabeto)] for i in range(5))
    return ("IM" if c["seg"] == "imovel" else "VE") + "-" + sufixo


def numero(v):
    try:
        return float(str(v).replace(",", "."))
    except (TypeError, ValueError):
        return 0.0


def abrir(opener, url, dados=None, tentativas=4):
    """Mesma política do coletor principal: insiste, não desliga certificado."""
    ultimo = None
    for i in range(tentativas):
        try:
            req = urllib.request.Request(url, data=dados, headers={
                "User-Agent": UA, "Referer": PAGINA,
                "X-Requested-With": "XMLHttpRequest"})
            with opener.open(req, timeout=40) as r:
                return r.status, r.read().decode("utf-8", "replace")
        except Exception as e:        # rede, TLS de nó ruim, 5xx
            ultimo = e
            time.sleep(5 * (i + 1))
    raise SystemExit(f"F2: não consegui acessar o fornecedor ({type(ultimo).__name__})")


def baixar():
    email = os.environ.get("F2_EMAIL", "").strip()
    senha = os.environ.get("F2_SENHA", "")
    if not BASE or not email or not senha:
        raise SystemExit("F2: faltam os Secrets F2_URL, F2_EMAIL e/ou "
                         "F2_SENHA (Settings > Secrets and variables > "
                         "Actions).")
    jar = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    abrir(opener, PAGINA)                           # cookie de sessão inicial
    corpo = urllib.parse.urlencode({"login_email": email,
                                    "senha": senha}).encode()
    _, resp = abrir(opener, LOGIN, corpo)
    # A página considera o login bom quando vem {"status": "ok"}. Do resto
    # da resposta só a `mensagem` vai para o log: o restante pode trazer
    # dados da conta, e o log de um repositório público é público.
    try:
        login = json.loads(resp)
    except ValueError:
        login = {}
    if login.get("status") != "ok":
        msg = str(login.get("mensagem") or "resposta fora do formato")[:120]
        raise SystemExit(f"F2: login recusado — {msg}. Confira os "
                         "Secrets F2_EMAIL e F2_SENHA.")
    _, texto = abrir(opener, LISTA)
    try:
        j = json.loads(texto)
    except ValueError:
        raise SystemExit("F2: login aceito, mas a lista não veio em JSON "
                         "— o endereço ou o formato da página mudou.")
    if not isinstance(j.get("dados"), list):
        raise SystemExit("F2: a lista veio sem o campo 'dados' — o "
                         "formato mudou.")
    return j


def normalizar(j):
    rel = {"lidas": 0, "incompletas": 0, "outros": 0, "gemeas": 0}
    saida, vistas = [], set()
    for r in j.get("dados") or []:
        rel["lidas"] += 1
        fin = (r.get("finalidade") or "").upper()
        seg = ("imovel" if "IM" in fin[:2] else
               "veiculo" if "AUTO" in fin or "VE" in fin[:2] else None)
        if not seg:
            rel["outros"] += 1
            continue
        credito, entrada = numero(r.get("credito")), numero(r.get("entrada"))
        prazo, parcela = int(numero(r.get("prazo"))), numero(r.get("parcela"))
        if not (credito > 0 and entrada > 0 and prazo > 0 and parcela > 0):
            rel["incompletas"] += 1
            continue
        c = {"seg": seg,
             "adm": (r.get("administradora") or "").strip(),
             "credito": round(credito),
             "entrada": round(entrada),
             "parcelas": prazo,
             "valorParcela": round(parcela, 2),
             "taxa": round(numero(r.get("taxa_transferencia"))),
             "fonte": "c"}
        chave = (seg, c["credito"], c["entrada"], c["adm"].lower(),
                 prazo, c["valorParcela"])
        if chave in vistas:
            rel["gemeas"] += 1
            continue
        vistas.add(chave)
        c["cod"] = codigo_f2(c)
        saida.append(c)
    return saida, rel


def main():
    ap = argparse.ArgumentParser(description="Coletor do fornecedor 2")
    ap.add_argument("--json", help="lê um JSON da lista já salvo, sem login")
    ap.add_argument("--saida", default="cotas-f2.json")
    a = ap.parse_args()

    j = json.load(open(a.json, encoding="utf-8")) if a.json else baixar()
    cotas, rel = normalizar(j)
    if not cotas:
        raise SystemExit("F2: zero cotas válidas — não gravo nada, para "
                         "o site não sair sem as cartas desse fornecedor "
                         "achando que é o estoque real.")
    with open(a.saida, "w", encoding="utf-8") as f:
        json.dump(cotas, f, ensure_ascii=False, indent=1)
    im = sum(c["seg"] == "imovel" for c in cotas)
    print(f"F2: atualizada em {j.get('ultima_atualizacao', '?')}")
    print(f"{rel['lidas']} linhas lidas · {rel['incompletas']} incompletas · "
          f"{rel['gemeas']} repetidas · {rel['outros']} de outro segmento")
    print(f"{len(cotas)} cotas válidas ({im} imóveis, {len(cotas) - im} "
          f"veículos) → {a.saida}")


if __name__ == "__main__":
    main()
