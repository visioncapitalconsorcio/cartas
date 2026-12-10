#!/usr/bin/env python3
"""
Site do cliente final — Vision / Cartas Contempladas

Junta os dois fornecedores num catálogo só, com o
preço do cliente direto, e gera site/ofertas/index.html com o mesmo visual,
filtros e detalhe do site do parceiro (reaproveita site.py).

Diferenças para o site do parceiro:
  * preço: entrada do fornecedor + AGIO_ENTRADA_CLIENTE sobre a própria
    entrada, arredondada para cima no múltiplo de R$ 50. O percentual vem de
    Secret, como as margens do parceiro;
  * nenhuma palavra sobre comissão, nem no código-fonte da página;
  * nada indica de qual fornecedor a carta vem;
  * taxa de transferência em reais quando o fornecedor informa;
  * lista em lotes de 60 com "mostrar mais": são ~1.500 cartas, e desenhar
    tudo de uma vez trava celular simples.

Uso: python3 site_cliente.py [cotas.json] [cotas-f2.json]
Se o arquivo do fornecedor 2 faltar (login falhou na rodada), o site sai só com
a LuME e o log avisa — melhor catálogo menor e verdadeiro do que velho.
"""
from urllib.parse import urlparse
import argparse, html, importlib.util, json, math, os, re, shutil, unicodedata
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))

# site.py tem o nome de um módulo interno do Python ("site"), então um
# `import site` traria o errado. Carrega pelo caminho do arquivo.
_spec = importlib.util.spec_from_file_location(
    "site_parceiro", os.path.join(AQUI, "site.py"))
P = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P)

from selecao import composta, linha_parcelas, normalizar_fone  # noqa: E402
import layout_cliente as L  # noqa: E402

LOTE = 60


# ------------------------------------------------------------ administradoras
def _chave(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode()
    return " ".join(s.upper().replace("-", " ").replace("/", " ").split())


# Cada fornecedor escreve o nome do seu jeito ("PORTO SEGURO" x "PORTO",
# "ITAÚ AUTO" x "ITAU"). Sem unificar, o filtro de administradora mostraria
# a mesma casa três vezes. O nome final é o da LuME, que já tem as cores e
# as regras de uso cadastradas.
APELIDOS = {
    "PORTO SEGURO": "PORTO",
    "ITAU A": "ITAU", "ITAU AUTO": "ITAU", "ITAU MOTOS": "ITAU",
    "BANCO DO BRASIL": "BCO BRASIL",
    "CNP CONSORCIO": "CNP", "CAIXA CNP": "CAIXA",
    "CNP EMBRACON": "CNP - Embracon",
}


def adm_unica(nome):
    k = _chave(nome)
    if k in APELIDOS:
        return APELIDOS[k]
    return "CNP - Embracon" if k == "CNP EMBRACON" else k


def regra_de(c, regras):
    """Regras de uso por administradora, do cache da LuME. Valem para a
    administradora, não para o fornecedor, então servem às duas fontes."""
    seg = "IMÓVEIS" if c["seg"] == "imovel" else "VEÍCULOS"
    alvo = _chave(c["adm"])
    for k, v in regras.items():
        s, a = k.split("|", 1)
        if s == seg and _chave(a) == alvo:
            return v
    return ""


# ------------------------------------------------------------------- preço
def precificar(cotas, agio, passo=50):
    saida = []
    for c in cotas:
        ef = math.ceil(c["entrada"] * (1 + agio) / passo) * passo
        if composta(c):
            ptotal = sum(b["parcelas"] * b["valor"] for b in c["blocos"])
        else:
            ptotal = c["parcelas"] * c["valorParcela"]
        total = ef + ptotal
        saida.append({**c, "entradaFinal": ef,
                      "parcelasTotal": round(ptotal),
                      "custoTotal": round(total),
                      "acima": round(total / c["credito"] - 1, 4),
                      "peso": round(ef / c["credito"], 4)})
    return saida


def juntar(lume, f2, regras):
    """
    Une as fontes e tira a mesma cota anunciada pelos dois fornecedores
    (acontece: ambos revendem de terceiros). Mesma cota = mesmo segmento,
    administradora, crédito, prazo e parcela. Fica a de menor entrada —
    o cliente vê o melhor preço, e você compra de quem vende mais barato.
    """
    # Só compara entre fornecedores: duas cotas parecidas do MESMO
    # fornecedor são cotas diferentes e ficam as duas.
    rel = {"duplicadas": 0}
    def chave(c):
        return (c["seg"], _chave(c["adm"]), round(c["credito"] / 100),
                c["parcelas"], round(c["valorParcela"]))
    prep = lambda c: dict(c, adm=adm_unica(c["adm"]),
                          regras=c.get("regras") or "")
    saida = [prep(c) for c in lume]
    da_lume = {chave(c): i for i, c in enumerate(saida)}
    for c in map(prep, f2):
        i = da_lume.get(chave(c))
        if i is None:
            saida.append(c)
            continue
        rel["duplicadas"] += 1
        if c["entrada"] < saida[i]["entrada"]:
            saida[i] = c
    for c in saida:
        if not c["regras"]:
            c["regras"] = regra_de(c, regras)
    return saida, rel


def dados_js(cartas, idx_regras):
    campos = ("cod", "seg", "adm", "credito", "entradaFinal", "parcelas",
              "valorParcela", "parcelasTotal", "custoTotal", "acima", "peso",
              "taxa")
    out = []
    for c in cartas:
        d = {k: c.get(k) for k in campos if c.get(k) not in (None, "", 0)}
        if c.get("regras"):
            d["r"] = idx_regras[c["regras"]]
        if composta(c):
            d["parc"] = linha_parcelas(c)
        out.append(d)
    return json.dumps(out, ensure_ascii=False, separators=(",", ":"))


# ---------------------------------------------------------------- página
def trocar(html, velho, novo, vezes=1):
    """Troca exata. Se o site.py mudar e o trecho sumir, para aqui — melhor
    do que publicar para o cliente uma página com texto de parceiro."""
    n = html.count(velho)
    if n != vezes:
        raise SystemExit(f"site_cliente: esperava {vezes}x e achei {n}x:\n"
                         f"  {velho[:90]!r}\nO site.py mudou; ajuste aqui.")
    return html.replace(velho, novo)


def pagina_cliente(cartas, cfg, equipe, quando):
    # Regras de uso se repetem por administradora: uma tabela só, e cada
    # carta guarda o índice.
    regras, idx = [], {}
    for c in cartas:
        t = c.get("regras") or ""
        if t and t not in idx:
            idx[t] = len(regras)
            regras.append(t)
    email = (cfg.get("email_parceiros") or "").strip()
    if not email:
        raise SystemExit("config.json: falta 'email_parceiros' (para onde vai o "
                         "formulário 'Seja parceiro').")
    out = L.montar({
        "cartas": cartas, "cartas_json": dados_js(cartas, idx),
        "regras_json": json.dumps(regras, ensure_ascii=False),
        "cfg": cfg, "equipe": equipe, "logo": P.logo_base64(),
        "quando": quando, "email_form": email})

    # Rede de segurança: nada de comissão ou de fornecedor na página final.
    # Os nomes dos fornecedores não ficam no código: vêm do Secret
    # TERMOS_PROIBIDOS (separados por vírgula), mais o domínio do F2_URL.
    baixo = out.lower()
    extras = [t.strip().lower() for t in
              os.environ.get("TERMOS_PROIBIDOS", "").split(",") if t.strip()]
    host = urlparse(os.environ.get("F2_URL", "")).hostname
    for proibido in ["comiss", "lume", "cartascontempladas"] + \
            extras + ([host] if host else []):
        m = re.search(r"\b" + re.escape(proibido), baixo)
        if m:
            i = m.start()
            raise SystemExit("site_cliente: um termo proibido apareceu na "
                             f"página do cliente, perto de: "
                             f"...{out[max(0, i-60):i]!r}")
    return out


def fotos_equipe(equipe, cfg):
    """Foto em img/equipe/<chave>.jpg; sem ela, a página mostra as iniciais."""
    for p in equipe:
        f = os.path.join(AQUI, "img", "equipe", p["chave"] + ".jpg")
        p["foto"] = f"img/equipe/{p['chave']}.jpg" if os.path.isfile(f) else ""
        p["cargo"] = (cfg.get("consultores", {}).get(p["chave"], {})
                      .get("cargo") or "Consultor")
    return equipe


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lume", nargs="?", default="cotas.json")
    ap.add_argument("f2", nargs="?", default="cotas-f2.json")
    ap.add_argument("--saida", default=os.path.join("site", "ofertas"))
    a = ap.parse_args()

    v = os.environ.get("AGIO_ENTRADA_CLIENTE", "").strip()
    if not v:
        raise SystemExit("Falta o Secret AGIO_ENTRADA_CLIENTE (fração do "
                         "ágio sobre a entrada). "
                         "Sem ele o cliente veria a entrada do fornecedor crua.")
    agio = float(v)
    if not 0 < agio < 0.5:
        raise SystemExit(f"AGIO_ENTRADA_CLIENTE={v} fora do esperado — use "
                         "fração, ex. 0.1 para 10%.")

    cfg = json.load(open(os.path.join(AQUI, "config.json"), encoding="utf-8"))
    equipe = []
    for chave, c in (cfg.get("consultores") or {}).items():
        try:
            equipe.append({"nome": c["nome"], "chave": chave,
                           "fone": normalizar_fone(c.get("fone", ""), chave)})
        except SystemExit:
            print(f"AVISO: WhatsApp do consultor '{chave}' inválido — fora do site.")
    if not equipe:
        raise SystemExit("Nenhum consultor com WhatsApp válido no config.json.")
    fotos_equipe(equipe, cfg)

    lume = json.load(open(a.lume, encoding="utf-8"))
    if os.path.isfile(a.f2):
        f2 = json.load(open(a.f2, encoding="utf-8"))
    else:
        f2 = []
        print("::warning::Sem cotas do fornecedor 2 nesta rodada — o site "
              "do cliente sai só com o primeiro.")
    regras_p = os.path.join(AQUI, "regras-lume.json")
    regras = json.load(open(regras_p, encoding="utf-8")) \
        if os.path.isfile(regras_p) else {}

    juntas, rel = juntar(lume, f2, regras)
    cartas = precificar(juntas, agio)
    cartas.sort(key=lambda c: c["credito"])

    agora = datetime.now(timezone(timedelta(hours=-3)))
    html = pagina_cliente(cartas, cfg, equipe, agora.strftime("%d/%m às %Hh%M"))
    os.makedirs(a.saida, exist_ok=True)
    # fotos vão junto: a página aponta para img/ relativo a ela
    shutil.copytree(os.path.join(AQUI, "img"), os.path.join(a.saida, "img"),
                    dirs_exist_ok=True, ignore=shutil.ignore_patterns("*.md"))
    destino = os.path.join(a.saida, "index.html")
    with open(destino, "w", encoding="utf-8") as f:
        f.write(html)

    sem_regra = sum(not c.get("regras") for c in cartas)
    print(f"cliente: {len(lume)} F1 + {len(f2)} F2 − "
          f"{rel['duplicadas']} anunciadas pelos dois = {len(cartas)} cartas")
    print(f"  ágio do cliente conferido · "
          f"{len(equipe)} consultores · {sem_regra} sem texto de regras")
    print(f"  → {destino} ({os.path.getsize(destino) // 1024} KB)")


if __name__ == "__main__":
    main()
