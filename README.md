# Cartas contempladas — sites do parceiro e do cliente

Coleta as cartas dos fornecedores, precifica com o ágio da Vision e publica
dois catálogos estáticos:

- `/cartas/` — parceiros credenciados (só LuME, com comissão);
- `/cartas/ofertas/` — cliente final (todos os fornecedores, sem comissão).

## Como roda

`.github/workflows/atualizar.yml` executa a cada 30 minutos, das 6h às 20h
de Brasília, e também sempre que alguém aperta **Run workflow**:

1. `coletor.py` lê a tabela e as regras de uso de cada administradora
   (cache em `regras-lume.json`, ~31 páginas por rodada, não uma por cota);
2. `site.py` gera `site/index.html` e as variantes por parceiro;
3. o resultado é comitado e publicado.

## Margens

`AGIO_CREDITO` e `COMISSAO_CREDITO` são lidos das variáveis de ambiente e,
na falta delas, do `marcas/*.json`. Em repositório público, cadastre os dois
em **Settings › Secrets and variables › Actions** e deixe o JSON com valores
de referência — assim a margem real não fica no código.

Site do cliente: `AGIO_ENTRADA_CLIENTE` e `TERMOS_PROIBIDOS`. Fornecedor 2:
`F2_URL`, `F2_EMAIL` e `F2_SENHA` — sem eles o site do cliente sai só com o
primeiro fornecedor.

## Contatos e rodapé

Tudo em `config.json`: WhatsApp, Instagram, endereço, CNPJ, horário e o FAQ.

## O que nunca entra aqui

O ID de cota da LuME. Ele é usado só para montar a URL das regras durante a
execução e descartado em seguida — não existe no `cotas.json` nem no site.


## Atualização de 30 em 30 minutos

Quem dispara a "Atualizar cartas" é o workflow **Relogio** (`relogio.yml`):
ele fica ligado e roda a atualização às :00 e :30, das 6h às 20h de
Brasília. Cada rodada do relógio dura ~5h40 e liga a próxima antes de
terminar; um agendamento a cada 3 h religa o relógio se a corrente parar.

- Para pausar: Actions → Relogio → "..." → Disable workflow.
- Para religar: Enable workflow e depois Run workflow.
