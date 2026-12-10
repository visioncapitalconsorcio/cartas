"""
Layout do site do cliente final — versão "clean" (dez/2026).

Referência pedida pelo Leonardo: o site de cartas contempladas da Servopa
(topo escuro com foto, seções claras, cartões arredondados com foto, filtros
na lateral, comparação com financiamento, perguntas em blocos, WhatsApp
flutuante). Do resto do mercado: juntar cartas com soma, compartilhar a
carta, aviso legal e "Seja parceiro".

Marca Vision: Montserrat, logo próprio, paleta grafite/cinza. O verde só
aparece nos botões de WhatsApp, que o cliente reconhece de longe.

Montagem por troca de marcadores (__NOME__) em vez de f-string: o CSS e o JS
têm chaves demais para escapar uma a uma.
"""
import html as H
import json
from urllib.parse import quote

E = H.escape

CSS = r"""
:root{
  --ink:#121418; --ink2:#2a2e35; --muted:#5d6470; --line:#e4e6ea; --soft:#f4f5f7;
  --dark:#0d0f13; --dark2:#161a20;
  --zap:#1fae5b; --zap2:#178f4a; --r:16px; --sh:0 10px 30px rgba(18,20,24,.07);
  --font:'Montserrat',system-ui,-apple-system,'Segoe UI',sans-serif;
}
*{box-sizing:border-box;margin:0;padding:0;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:80px}
body{font:15.5px/1.6 var(--font);color:var(--ink);background:#fff;overflow-x:clip;
  -webkit-font-smoothing:antialiased}
img{display:block;max-width:100%}
a{color:inherit}
button,input,select,textarea{font:inherit;color:inherit}
.w{max-width:1240px;margin:0 auto;padding:0 24px}
.sec{padding:96px 0}
.sec.soft{background:var(--soft)}
.sec.dark{background:var(--dark);color:#eef0f3}
.tag{display:inline-flex;align-items:center;gap:8px;padding:6px 14px;border-radius:99px;
  font-size:11.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;
  background:#eceef1;color:var(--ink2)}
.dark .tag{background:rgba(255,255,255,.08);color:#d7dae0;border:1px solid rgba(255,255,255,.12)}
.h2{font-size:clamp(28px,3.6vw,42px);line-height:1.12;font-weight:800;letter-spacing:-.02em;
  margin:16px 0 12px;text-wrap:balance}
.h2 em{font-style:normal;color:#7b818c}
.dark .h2 em{color:#9aa0aa}
.sub{color:var(--muted);font-size:17px;max-width:60ch}
.dark .sub{color:#a9aeb7}
.cab{text-align:center;margin-bottom:48px}
.cab .sub{margin:0 auto}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;height:52px;
  padding:0 26px;border-radius:12px;font-weight:700;font-size:15px;text-decoration:none;
  border:1.5px solid transparent;cursor:pointer;transition:transform .15s,background .15s,border-color .15s;
  white-space:nowrap}
.btn:hover{transform:translateY(-1px)}
.btn:disabled{opacity:.6;cursor:wait}
.btn svg{width:19px;height:19px;flex:none}
.b-pri{background:var(--ink);color:#fff}
.b-pri:hover{background:#000}
.b-cla{background:#fff;color:var(--ink)}
.b-out{border-color:rgba(255,255,255,.35);color:#fff}
.b-out:hover{border-color:#fff}
.b-lin{border-color:var(--line);background:#fff;color:var(--ink)}
.b-lin:hover{border-color:var(--ink)}
.b-zap{background:var(--zap);color:#fff}
.b-zap:hover{background:var(--zap2)}
.b-sm{height:42px;padding:0 16px;font-size:14px;border-radius:10px}
:focus-visible{outline:2.5px solid #6b8cff;outline-offset:2px}

/* topo */
.nav{position:fixed;inset:0 0 auto;z-index:40;transition:background .25s,box-shadow .25s}
.nav.sol{background:rgba(13,15,19,.92);backdrop-filter:blur(10px);box-shadow:0 1px 0 rgba(255,255,255,.06)}
.nav .w{display:flex;align-items:center;gap:28px;height:76px}
.logo{display:flex;align-items:center;gap:11px;text-decoration:none;color:#fff}
.logo img{height:30px;width:auto}
.logo b{font-weight:600;letter-spacing:.38em;font-size:14px}
.menu{display:flex;gap:26px;margin-left:auto}
.menu a{color:#cfd3da;text-decoration:none;font-size:14px;font-weight:600}
.menu a:hover{color:#fff}
.nav .btn{height:44px;font-size:14px}
.hamb{display:none;margin-left:auto;width:44px;height:44px;border-radius:10px;border:1px solid rgba(255,255,255,.18);
  background:transparent;color:#fff;cursor:pointer}
@media(max-width:1020px){
  .menu{display:none;position:absolute;top:76px;left:0;right:0;flex-direction:column;gap:0;
    background:#0d0f13;padding:8px 0 16px;border-bottom:1px solid rgba(255,255,255,.08)}
  .nav.ab .menu{display:flex}
  .nav.ab{background:#0d0f13}
  .menu a{padding:14px 24px;font-size:16px}
  .nav .btn{display:none}
  .hamb{display:grid;place-items:center}
}

/* capa */
.hero{position:relative;min-height:min(820px,100svh);display:grid;align-items:center;
  color:#fff;overflow:hidden;background:#0b0d11}
.hero .bg{position:absolute;inset:0;background:center 62%/cover no-repeat;transform:scale(1.04);
  animation:dz 14s ease-out forwards}
@keyframes dz{to{transform:scale(1)}}
.hero::after{content:"";position:absolute;inset:0;
  background:linear-gradient(180deg,rgba(11,13,17,.72) 0%,rgba(11,13,17,.55) 45%,rgba(11,13,17,.92) 100%)}
.hero .w{position:relative;z-index:2;text-align:center;padding-top:110px;padding-bottom:90px}
.hero .tag{background:rgba(255,255,255,.1);color:#e6e8ec;border:1px solid rgba(255,255,255,.18)}
.hero h1{margin:22px auto 18px;max-width:16ch;font-size:clamp(36px,6.2vw,72px);line-height:1.02;
  font-weight:800;letter-spacing:-.03em;text-wrap:balance}
.hero h1 span{display:block;font-weight:300;letter-spacing:.18em;text-transform:uppercase;
  font-size:.42em;margin-bottom:12px;color:#d9dce2}
.hero p{color:#d3d7de;font-size:clamp(16px,1.6vw,19px);max-width:52ch;margin:0 auto}
.hero .acts{display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:32px}
.chips{display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:44px}
.chip{display:flex;align-items:center;gap:12px;padding:12px 18px;border-radius:14px;
  background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);backdrop-filter:blur(6px);
  text-decoration:none;color:#fff}
.chip b{font-size:24px;font-weight:800;font-variant-numeric:tabular-nums;white-space:nowrap}
.chip small{font-size:13px;color:#c9cdd4;font-weight:600;line-height:1.2;text-align:left}
.chip svg{width:22px;height:22px;color:#c9cdd4;flex:none}

/* benefícios */
.bens{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:-58px;position:relative;z-index:3}
.bem{background:#fff;border-radius:var(--r);padding:24px 22px;box-shadow:var(--sh);border:1px solid var(--line)}
.bem i{display:grid;place-items:center;width:44px;height:44px;border-radius:12px;background:var(--soft);margin-bottom:14px}
.bem i svg{width:22px;height:22px}
.bem h3{font-size:16px;font-weight:700;margin-bottom:4px}
.bem p{font-size:14px;color:var(--muted);line-height:1.5}
@media(max-width:900px){.bens{grid-template-columns:repeat(2,minmax(0,1fr));margin-top:-40px}}
@media(max-width:520px){.bens{grid-template-columns:1fr}}

/* catálogo */
.cat{display:grid;grid-template-columns:280px minmax(0,1fr);gap:28px;align-items:start}
.filtros{position:sticky;top:96px;background:#fff;border:1px solid var(--line);border-radius:var(--r);
  padding:22px;box-shadow:var(--sh)}
.filtros h3{font-size:16px;font-weight:800;display:flex;align-items:center;gap:8px;margin-bottom:6px}
.fg{padding:16px 0;border-top:1px solid var(--line)}
.fg:first-of-type{border-top:0}
.fg>label,.fg>.lb{display:block;font-size:11.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;
  color:var(--muted);margin-bottom:10px}
.segs{display:grid;gap:8px}
.sg{display:flex;align-items:center;gap:10px;height:44px;padding:0 14px;border-radius:10px;border:1.5px solid var(--line);
  background:#fff;cursor:pointer;font-weight:600;font-size:14.5px;text-align:left}
.sg svg{width:18px;height:18px;color:var(--muted)}
.sg .n{margin-left:auto;font-size:12.5px;color:var(--muted);font-weight:600}
.sg.on{border-color:var(--ink);background:var(--ink);color:#fff}
.sg.on svg,.sg.on .n{color:#cfd3da}
.dois{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.inp{width:100%;height:44px;border-radius:10px;border:1.5px solid var(--line);padding:0 12px;background:#fff;font-size:16px}
.inp:focus{border-color:var(--ink);outline:0}
select.inp{appearance:none;background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 12'%3E%3Cpath d='M2.5 4.5 6 8l3.5-3.5' stroke='%235d6470' stroke-width='1.5' fill='none'/%3E%3C/svg%3E") no-repeat right 12px center/12px;padding-right:32px}
.atalhos{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.at{height:32px;padding:0 11px;border-radius:99px;border:1px solid var(--line);background:#fff;font-size:12.5px;
  font-weight:600;cursor:pointer;color:var(--ink2)}
.at.on{background:var(--ink);border-color:var(--ink);color:#fff}
.limpar{width:100%;margin-top:6px}
.topo-l{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:16px}
.topo-l .q{flex:1 1 260px;position:relative}
.topo-l .q svg{position:absolute;left:13px;top:50%;transform:translateY(-50%);width:18px;height:18px;color:var(--muted)}
.topo-l .q .inp{padding-left:40px}
.topo-l select{width:auto;min-width:220px}
.conta{font-size:14px;color:var(--muted);margin-bottom:14px;display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap}
.conta b{color:var(--ink)}
.abrir-f{display:none}
.grade{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.carta{background:#fff;border:1px solid var(--line);border-radius:var(--r);overflow:hidden;display:flex;flex-direction:column;
  transition:box-shadow .2s,transform .2s}
.carta:hover{box-shadow:0 16px 40px rgba(18,20,24,.1);transform:translateY(-2px)}
.carta .ft{position:relative;aspect-ratio:16/10;background:#dfe2e6 center/cover;cursor:pointer}
.carta .ft::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.28),rgba(0,0,0,0) 40%)}
.selo{position:absolute;z-index:2;top:12px;display:inline-flex;align-items:center;gap:6px;height:28px;padding:0 10px;
  border-radius:8px;font-size:11.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;
  background:rgba(13,15,19,.78);color:#fff;backdrop-filter:blur(4px)}
.selo svg{width:14px;height:14px}
.selo.l{left:12px}.selo.r{right:12px;letter-spacing:.04em}
.esc{position:absolute;z-index:2;left:12px;bottom:12px;height:24px;padding:0 9px;border-radius:6px;font-size:11px;font-weight:700;
  background:#fff;color:var(--ink);display:flex;align-items:center}
.carta .cp{padding:18px 18px 16px;display:flex;flex-direction:column;flex:1}
.adm{font-size:12.5px;font-weight:700;color:var(--muted);letter-spacing:.04em;text-transform:uppercase}
.rot{font-size:11.5px;font-weight:700;color:var(--muted);letter-spacing:.1em;text-transform:uppercase;margin-top:10px}
.cred{font-size:26px;font-weight:800;letter-spacing:-.02em;font-variant-numeric:tabular-nums;line-height:1.15}
.ln{display:flex;justify-content:space-between;gap:10px;font-size:14px;padding:7px 0;border-bottom:1px dashed #eceef1}
.ln:last-of-type{border-bottom:0}
.ln span{color:var(--muted)}
.ln b{font-weight:700;font-variant-numeric:tabular-nums;white-space:nowrap}
.dados{margin:12px 0 14px}
.acoes-c{display:grid;grid-template-columns:1fr auto;gap:8px;margin-top:auto}
.acoes-c .b-zap{width:42px;padding:0}
.junta{display:flex;align-items:center;gap:8px;margin-top:10px;font-size:13px;color:var(--muted);cursor:pointer;user-select:none}
.junta input{width:18px;height:18px;accent-color:var(--ink)}
.ilus{font-size:12.5px;color:var(--muted)}
#mais{display:flex;margin:28px auto 0}
#mais[hidden]{display:none}
.vazio{text-align:center;padding:60px 20px;border:1.5px dashed var(--line);border-radius:var(--r);color:var(--muted)}
.vazio b{display:block;color:var(--ink);font-size:18px;margin-bottom:6px}
@media(max-width:1180px){.grade{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:900px){
  .cat{grid-template-columns:1fr}
  .filtros{position:fixed;inset:0 0 0 auto;width:min(360px,100%);z-index:60;border-radius:0;overflow:auto;
    transform:translateX(105%);transition:transform .25s;top:0}
  .filtros.ab{transform:none}
  .abrir-f{display:inline-flex}
  .fecha-f{display:flex!important}
}
@media(max-width:600px){.grade{grid-template-columns:1fr}.topo-l select{flex:1 1 100%}}
.fecha-f{display:none;margin-left:auto;width:40px;height:40px;border-radius:10px;border:1px solid var(--line);background:#fff;
  align-items:center;justify-content:center;cursor:pointer}
.veu{position:fixed;inset:0;background:rgba(10,12,16,.45);z-index:55;display:none}
.veu.on{display:block}

/* barra de juntar */
.barra{position:fixed;left:50%;bottom:18px;transform:translate(-50%,160%);z-index:45;width:min(760px,calc(100% - 24px));
  background:var(--ink);color:#fff;border-radius:16px;padding:14px 16px 14px 20px;display:flex;align-items:center;gap:16px;
  box-shadow:0 20px 50px rgba(0,0,0,.3);transition:transform .25s}
.barra:not(.on){visibility:hidden}
.barra.on{transform:translate(-50%,0)}
.barra .t{flex:1;font-size:13.5px;color:#c9cdd4;line-height:1.4}
.barra .t b{color:#fff;font-size:15px}
.barra .x{background:none;border:0;color:#c9cdd4;cursor:pointer;font-size:13px;text-decoration:underline;text-align:left}
.b-acs{display:flex;flex-direction:column;gap:4px}
.j-aviso{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:14px;
  padding:12px 16px;border-radius:12px;background:#eef1f5;border:1px solid #d9dee6;font-size:14px;font-weight:600;color:var(--ink2)}
.j-aviso[hidden]{display:none}
.j-aviso .x{background:none;border:0;cursor:pointer;font:inherit;font-size:13px;text-decoration:underline;color:var(--ink)}
.b-regra{display:block;font-size:12px;color:#9aa0aa;margin-top:2px}
.b-regra.alerta{color:#ffd27a;font-weight:600}
.tb .jt input:disabled{opacity:.3;cursor:not-allowed}
@media(max-width:600px){
  .barra{flex-direction:column;align-items:stretch;gap:10px;padding:14px 16px;bottom:12px}
  .barra .t{font-size:13px}
  .b-acs{flex-direction:row;gap:16px}
  .barra .btn{width:100%}
  .b-regra:not(.alerta){display:none}
  body.junta-on .zapf{bottom:190px}
}

/* detalhe */
dialog{border:0;border-radius:20px;padding:0;width:min(640px,calc(100% - 24px));max-height:calc(100svh - 32px);
  margin:auto;box-shadow:0 30px 80px rgba(0,0,0,.35);color:var(--ink)}
dialog::backdrop{background:rgba(10,12,16,.6)}
.dt{position:relative;aspect-ratio:16/7;background:center/cover}
.dt::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.1),rgba(0,0,0,.65))}
.dt .tt{position:absolute;z-index:2;left:24px;bottom:18px;right:70px;color:#fff}
.dt .tt small{font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#dfe2e6}
.dt .tt b{display:block;font-size:30px;font-weight:800;letter-spacing:-.02em}
.fecha{position:absolute;z-index:3;top:14px;right:14px;width:40px;height:40px;border-radius:50%;border:0;
  background:rgba(255,255,255,.92);cursor:pointer;display:grid;place-items:center}
.dc{padding:22px 24px 26px}
.dc .ln{font-size:15px;padding:10px 0}
.dc .ln.big b{font-size:19px}
.nota{font-size:13px;color:var(--muted);background:var(--soft);border-radius:12px;padding:12px 14px;margin-top:14px;line-height:1.55}
.regras{margin-top:14px}
.regras summary{cursor:pointer;font-weight:700;font-size:14.5px;padding:10px 0}
.regras pre{white-space:pre-wrap;font:13.5px/1.6 var(--font);color:var(--ink2);background:var(--soft);border-radius:12px;padding:14px}
.cons{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px;margin-top:18px}
.cons .btn{height:50px}
.comp{display:flex;gap:10px;margin-top:10px;flex-wrap:wrap}
.comp .btn{flex:1 1 150px;white-space:normal;font-size:13.5px;line-height:1.2;text-align:center}
.aviso{font-size:12.5px;color:var(--muted);margin-top:8px;min-height:18px;overflow-wrap:anywhere}

/* como funciona */
.passos{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.passo{border-radius:var(--r);overflow:hidden;background:#fff;border:1px solid var(--line)}
.passo .ft{aspect-ratio:4/3;background:center/cover;position:relative}
.passo .ft span{position:absolute;left:14px;top:14px;width:38px;height:38px;border-radius:10px;background:#fff;
  display:grid;place-items:center;font-weight:800;font-size:15px}
.passo .tx{padding:18px 20px 22px}
.passo h3{font-size:17px;font-weight:700;margin-bottom:6px}
.passo p{font-size:14.5px;color:var(--muted)}
@media(max-width:1000px){.passos{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.passos{grid-template-columns:1fr}}

/* comparação */
.vs{display:grid;grid-template-columns:1fr 1fr;gap:20px;max-width:980px;margin:0 auto}
.vsc{border-radius:20px;padding:30px;border:1px solid rgba(255,255,255,.12);background:var(--dark2)}
.vsc.bom{background:#fff;color:var(--ink);border-color:#fff}
.vsc h3{font-size:20px;font-weight:800;display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:18px}
.vsc h3 small{font-size:11px;letter-spacing:.12em;text-transform:uppercase;background:var(--ink);color:#fff;
  padding:5px 10px;border-radius:99px}
.vsc li{list-style:none;display:grid;grid-template-columns:24px 1fr;gap:12px;padding:12px 0;border-top:1px solid rgba(127,127,127,.18)}
.vsc li:first-child{border-top:0}
.vsc li b{display:block;font-size:15.5px}
.vsc li span{font-size:14px;color:#9aa0aa}
.vsc.bom li span{color:var(--muted)}
.vsc li svg{width:22px;height:22px;margin-top:2px}
.vsc.bom li svg{color:var(--zap)}
.vsc:not(.bom) li svg{color:#8a8f98}
@media(max-width:800px){.vs{grid-template-columns:1fr}}

/* quem somos */
.sobre{display:grid;grid-template-columns:1.05fr 1fr;gap:56px;align-items:center}
.sobre .ft{border-radius:20px;aspect-ratio:4/5;max-height:620px;width:100%;background:center 30%/cover;position:relative;overflow:hidden}
.sobre .ft span{position:absolute;left:16px;bottom:16px;background:rgba(255,255,255,.92);border-radius:10px;padding:8px 12px;
  font-size:12.5px;font-weight:700}
.sobre .sub+.sub{margin-top:14px}
.dados-v{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:26px}
.dados-v div{background:var(--soft);border-radius:14px;padding:16px}
.dados-v b{display:block;font-size:15px}
.dados-v span{font-size:13px;color:var(--muted)}
.equipe{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,280px));gap:20px;margin-top:56px;justify-content:center}
.pes{border-radius:var(--r);overflow:hidden;border:1px solid var(--line);background:#fff;text-align:center}
.pes .ft{aspect-ratio:4/5;background:#e9ebee center top/cover;display:grid;place-items:center;font-size:64px;font-weight:800;color:#9aa0aa}
.pes .tx{padding:18px}
.pes h3{font-size:18px;font-weight:700}
.pes small{display:block;color:var(--muted);font-size:13px;margin:2px 0 14px}
.pes .btn{width:100%}
@media(max-width:900px){.sobre{grid-template-columns:1fr;gap:32px}.dados-v{grid-template-columns:1fr}}

/* parceiro */
.parc{display:grid;grid-template-columns:1fr 1.1fr;gap:48px;align-items:start}
.vant{list-style:none;margin-top:26px;display:grid;gap:14px}
.vant li{display:grid;grid-template-columns:40px 1fr;gap:14px;align-items:start}
.vant i{display:grid;place-items:center;width:40px;height:40px;border-radius:11px;background:rgba(255,255,255,.08)}
.vant i svg{width:20px;height:20px}
.vant b{display:block;font-size:15.5px}
.vant span{font-size:14px;color:#a9aeb7}
.form{background:#fff;color:var(--ink);border-radius:20px;padding:30px;box-shadow:0 30px 80px rgba(0,0,0,.35);position:relative}
.form h3{font-size:22px;font-weight:800;margin-bottom:4px}
.form>p{font-size:14px;color:var(--muted);margin-bottom:18px}
.fr{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.fc{margin-bottom:12px}
.fc label{display:block;font-size:13px;font-weight:700;margin-bottom:6px}
.fc label i{color:#b23b3b;font-style:normal}
textarea.inp{height:96px;padding:12px;resize:vertical}
.ok-lgpd{display:flex;gap:10px;font-size:13px;color:var(--muted);margin:6px 0 16px;line-height:1.45;cursor:pointer}
.ok-lgpd input{width:18px;height:18px;flex:none;margin-top:2px;accent-color:var(--ink)}
.form .btn{width:100%}
.msg-f{margin-top:12px;font-size:14px;border-radius:12px}
.msg-f.ok{background:#e9f7ef;color:#14532d;padding:14px}
.msg-f.er{background:#fdeeee;color:#7f1d1d;padding:14px}
.hp{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}
@media(max-width:900px){.parc{grid-template-columns:1fr}}
@media(max-width:520px){.fr{grid-template-columns:1fr}.form{padding:22px}}

/* dúvidas */
.faq{max-width:860px;margin:0 auto;display:grid;gap:12px}
.faq details{border:1px solid var(--line);border-radius:14px;background:#fff;padding:0 22px}
.faq summary{list-style:none;cursor:pointer;padding:20px 0;font-weight:700;font-size:16px;display:flex;justify-content:space-between;gap:16px;align-items:center}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";flex:none;width:30px;height:30px;border-radius:50%;border:1px solid var(--line);display:grid;place-items:center;
  font-weight:500;font-size:18px;color:var(--muted)}
.faq details[open] summary::after{content:"–"}
.faq details p{color:var(--muted);padding-bottom:20px;font-size:15px}

/* chamada final e rodapé */
.final{position:relative;color:#fff;text-align:center;padding:110px 0;overflow:hidden;background:#0b0d11}
.final .bg{position:absolute;inset:0;background:center/cover;opacity:.35}
.final .w{position:relative}
.final h2{font-size:clamp(30px,4.4vw,52px);font-weight:800;letter-spacing:-.02em;line-height:1.08;margin-bottom:14px;text-wrap:balance}
.final p{color:#cfd3da;font-size:17px;margin-bottom:28px}
.final .acts{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
footer{background:#08090c;color:#a9aeb7;padding:64px 0 34px;font-size:14px}
.rg{display:grid;grid-template-columns:1.5fr 1fr 1fr 1fr;gap:36px}
footer h4{color:#fff;font-size:13px;letter-spacing:.12em;text-transform:uppercase;margin-bottom:14px}
footer a{display:block;text-decoration:none;color:#cfd3da;margin-bottom:9px}
footer a:hover{color:#fff}
.legal{margin-top:40px;padding-top:24px;border-top:1px solid #1b1e24;font-size:12.5px;line-height:1.6;color:#80868f}
@media(max-width:900px){.rg{grid-template-columns:1fr 1fr}}
@media(max-width:520px){.rg{grid-template-columns:1fr}.sec{padding:72px 0}}

/* pré-análise: o diferencial */
.pre{padding:84px 0 0}
.pre-box{position:relative;overflow:hidden;border-radius:24px;padding:48px;color:#eef0f3;
  background:radial-gradient(circle at 88% 12%,#2e3138 0%,#16181d 45%,#0d0f13 100%);
  display:grid;grid-template-columns:1.05fr 1fr;gap:44px;align-items:center}
.pre-box .tag{background:rgba(255,255,255,.1);color:#fff;border:1px solid rgba(255,255,255,.2)}
.pre-box .h2{color:#fff}
.pre-box .h2 em{color:#b9bec7}
.pre-box .sub{color:#c3c8d0}
.pre-box .sub b{color:#fff}
.pre-box .btn{margin-top:26px}
.pre-selo{display:inline-flex;align-items:center;gap:14px;margin-top:26px;padding:14px 18px;border-radius:14px;
  background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14)}
.pre-selo b{font-size:34px;font-weight:800;letter-spacing:-.02em;line-height:1}
.pre-selo span{font-size:14px;color:#c3c8d0;line-height:1.3}
.pre-lista{list-style:none;display:grid;gap:12px}
.pre-lista li{display:grid;grid-template-columns:44px 1fr;gap:14px;align-items:start;background:rgba(255,255,255,.05);
  border:1px solid rgba(255,255,255,.1);border-radius:16px;padding:16px}
.pre-lista i{display:grid;place-items:center;width:44px;height:44px;border-radius:12px;background:#fff;color:var(--ink)}
.pre-lista i svg{width:22px;height:22px}
.pre-lista b{display:block;font-size:16px;color:#fff}
.pre-lista span{font-size:14px;color:#b9bec7}
.pre-mini{font-size:12.5px;color:#8f95a0;margin-top:14px}
@media(max-width:900px){.pre-box{grid-template-columns:1fr;padding:30px 22px;gap:28px}}

/* filtros em faixa acima da tabela */
.cat{grid-template-columns:1fr!important;gap:18px}
@media(min-width:901px){.filtros{position:static}}
.fh{display:flex;align-items:center;gap:10px;margin-bottom:14px}
.fh h3{margin:0}
.fgrid{display:grid;grid-template-columns:1.25fr 1.5fr 1fr 1fr 1.1fr;gap:20px;align-items:start}
.fgrid .fg{padding:0;border:0}
.fgrid .segs{display:flex;gap:6px;flex-wrap:wrap}
.fgrid .sg{height:40px;padding:0 12px;font-size:13.5px;gap:7px}
.fgrid .sg .n{margin-left:2px}
.fbase{display:flex;justify-content:flex-end;margin-top:14px}
.fbase .limpar{width:auto;margin:0}
@media(max-width:1100px){.fgrid{grid-template-columns:1fr 1fr 1fr}}
@media(max-width:900px){.fgrid{grid-template-columns:1fr}.fgrid .sg{flex:1}.fbase .limpar{width:100%}}

/* tabela de cartas */
.tabela{border:1px solid var(--line);border-radius:16px;overflow:hidden;background:#fff;box-shadow:var(--sh)}
.tb{width:100%;border-collapse:collapse;font-size:14.5px}
.tb th{background:var(--soft);text-align:left;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);
  padding:14px;font-weight:700;white-space:nowrap;user-select:none}
.tb th.n,.tb td.n{text-align:right}
.tb th[data-o]{cursor:pointer}
.tb th[data-o]::after{content:" ↕";opacity:.45}
.tb th.on{color:var(--ink)}
.tb th.on::after{content:" ↓";opacity:1}
.tb td{padding:13px 14px;border-top:1px solid var(--line);vertical-align:middle;font-variant-numeric:tabular-nums}
.tb tbody tr:hover td{background:#fafbfc}
.tb .cod{font-weight:700;font-size:13px;letter-spacing:.03em;white-space:nowrap}
.tb .tp{display:inline-flex;align-items:center;gap:7px;font-weight:600;white-space:nowrap}
.tb .tp svg{width:17px;height:17px;color:var(--muted)}
.tb .adm-t{font-weight:600;color:var(--ink2);font-size:13px;letter-spacing:.03em;text-transform:uppercase}
.tb .vc{font-weight:800;font-size:16px;white-space:nowrap}
.tb .vb{font-weight:700;white-space:nowrap}
.tb .pc{white-space:nowrap}
.tb .escl{display:block;font-size:11px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.06em}
.tb .jt{text-align:center}
.tb .jt input{width:18px;height:18px;accent-color:var(--ink);cursor:pointer}
.tb .ac{white-space:nowrap}
.acw{display:flex;gap:6px;justify-content:flex-end;align-items:center}
.tb .ac .btn{height:38px;padding:0 14px;font-size:13.5px}
.tb .ac .b-zap{width:38px;padding:0}
@media(max-width:900px){
  .tabela{border:0;box-shadow:none;background:transparent;border-radius:0}
  .tb thead{display:none}
  .tb,.tb tbody{display:block}
  .tb tr{display:grid;grid-template-columns:1fr 1fr;gap:6px 14px;background:#fff;border:1px solid var(--line);
    border-radius:14px;padding:14px 16px;margin-bottom:12px}
  .tb td{border:0;padding:0;text-align:left!important}
  .tb td[data-l]::before{content:attr(data-l);display:block;font-size:10.5px;font-weight:700;letter-spacing:.1em;
    text-transform:uppercase;color:var(--muted)}
  .tb td.cod-c,.tb td.tp-c{grid-row:1}
  .tb td.tp-c{text-align:right!important}
  .tb td.tp-c::before,.tb td.cod-c::before{display:none!important}
  .tb td.jt{grid-column:1/-1;display:flex;align-items:center;gap:8px;font-size:13px;color:var(--muted)}
  .tb td.jt::before{display:none!important}
  .tb td.jt::after{content:"Juntar com outras cartas"}
  .tb td.jt.off::after{content:"Só junta mesma administradora e tipo";color:#9aa0aa}
  .tb td.ac{grid-column:1/-1;margin-top:6px}
  .acw{display:grid;grid-template-columns:1fr auto;gap:8px}
  .tb .ac .btn{height:44px}
  .tb .ac .b-zap{width:44px;margin:0}
}

/* cabeçalho do detalhe, sem foto */
.dt{aspect-ratio:auto!important;min-height:150px;background:radial-gradient(circle at 85% 20%,#2e3138,#0d0f13 70%)!important}
.dt::after{display:none}
.pre-n{background:#eef7f1!important;color:#14532d!important}
.pre-n b{color:#0f3d22}
.sobre .ft span:first-child{top:16px;bottom:auto}
.sobre .credito{position:absolute;right:12px;bottom:12px;left:auto!important;background:rgba(0,0,0,.55)!important;
  color:#e6e8ec;font-size:10.5px!important;font-weight:500!important;padding:4px 8px!important;border-radius:6px!important}
.sobre .credito a{color:#fff}

.zapf{position:fixed;right:20px;bottom:20px;z-index:44;width:60px;height:60px;border-radius:50%;background:var(--zap);
  display:grid;place-items:center;box-shadow:0 12px 30px rgba(31,174,91,.4);color:#fff;transition:bottom .25s}
.zapf svg{width:30px;height:30px}
body.junta-on .zapf{bottom:110px}
.rv{opacity:0;transform:translateY(22px);transition:opacity .7s,transform .7s}
.rv.vis{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.rv{opacity:1;transform:none}}
"""

ICO = {
    "imovel": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/><path d="M10 21v-6h4v6"/></svg>',
    "veiculo": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 17h14v-4l-2-5H7l-2 5z"/><path d="M3 13h18"/><circle cx="7.5" cy="17.5" r="1.8"/><circle cx="16.5" cy="17.5" r="1.8"/></svg>',
    "todas": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>',
    "zap": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21c5.46 0 9.91-4.45 9.91-9.91C21.95 6.45 17.5 2 12.04 2Zm5.8 14.03c-.24.68-1.43 1.33-1.97 1.38-.5.05-1.14.07-1.84-.12-.42-.13-.97-.31-1.66-.61-2.92-1.26-4.830-4.2-4.97-4.4-.15-.2-1.19-1.58-1.19-3.02 0-1.43.75-2.14 1.02-2.43.27-.29.58-.37.78-.37h.56c.18 0 .42-.07.66.5.24.58.83 2 .9 2.15.07.15.12.32.02.52-.1.2-.15.32-.29.49-.15.17-.31.39-.44.52-.15.15-.3.31-.13.6.17.29.76 1.25 1.63 2.02 1.12 1 2.06 1.31 2.35 1.46.29.15.46.12.63-.07.17-.2.73-.85.92-1.14.2-.29.39-.24.66-.15.27.1 1.7.8 1.99.95.29.15.49.22.56.34.07.12.07.7-.17 1.38Z"/></svg>',
    "busca": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg>',
    "filtro": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" width="18" height="18"><path d="M3 5h18l-7 8v6l-4 2v-8z"/></svg>',
    "ok": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/></svg>',
    "x": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="m9 9 6 6M15 9l-6 6"/></svg>',
    "fechar": '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "relogio": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "olho": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/></svg>',
    "chave": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3M15 8l2 2"/></svg>',
    "grafico": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 20h18"/><path d="M6 16v-5M11 16V7M16 16v-8M21 16V4"/></svg>',
    "lista": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/></svg>',
    "apoio": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="2" y="14" width="5" height="6" rx="1.5"/><rect x="17" y="14" width="5" height="6" rx="1.5"/></svg>',
    "compart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/></svg>',
}

PERGUNTA_PRE = {
    "p": "Preciso pagar algo para saber se posso comprar a carta?",
    "r": ("Não. Antes de qualquer sinal ou entrada, a Vision faz uma pré-análise: confere se a "
          "cota pode ser transferida para o seu nome, se a sua renda é compatível com as parcelas, "
          "se você se enquadra nas regras da administradora e se o imóvel ou veículo que você quer "
          "comprar é aceito pela carta. Se você não for elegível, não tem nenhum custo. A aprovação "
          "final da transferência é sempre da administradora."),
}

PERGUNTA_JUNTA = {
    "p": "Posso juntar duas ou mais cartas?",
    "r": ("Sim, desde que todas sejam da mesma administradora e do mesmo tipo: imóvel com "
          "imóvel, veículo com veículo. Cartas de administradoras ou tipos diferentes não podem "
          "ser juntadas. No site, marque \"Juntar\" na primeira carta: a tabela passa a mostrar "
          "só as cartas que podem ser somadas com ela."),
}

UFS = "AC AL AP AM BA CE DF ES GO MA MT MS MG PA PB PR PE PI RJ RN RS RO RR SC SP SE TO".split()

HTML = r"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive">
<meta name="description" content="Cartas de consórcio contempladas disponíveis hoje — imóveis e veículos com crédito liberado, sem esperar sorteio. Vision, Passos/MG.">
<meta name="theme-color" content="#0d0f13">
<title>Vision — Cartas de consórcio contempladas</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700;800&display=swap">
<link rel="preload" as="image" href="img/hero-casa.jpg">
<style>__CSS__</style>
</head>
<body>

<header class="nav" id="nav">
  <div class="w">
    <a class="logo" href="#topo" aria-label="Vision — início"><img src="__LOGO__" alt=""><b>VISION</b></a>
    <nav class="menu" aria-label="Seções">
      <a href="#cartas">Cartas</a><a href="#preanalise">Pré-análise</a><a href="#como">Como funciona</a>
      <a href="#sobre">Quem somos</a><a href="#parceiro">Seja parceiro</a><a href="#duvidas">Dúvidas</a>
    </nav>
    <a class="btn b-cla" href="#cartas">Quero minha carta</a>
    <button class="hamb" id="hamb" aria-label="Abrir menu">__I_menu__</button>
  </div>
</header>

<section class="hero" id="topo">
  <div class="bg" style="background-image:url(img/hero-casa.jpg)"></div>
  <div class="w">
    <span class="tag">Pré-análise sem custo antes de qualquer pagamento</span>
    <h1><span>Cartas de crédito</span>já contempladas</h1>
    <p>Imóvel ou veículo sem sorteio e sem espera. Antes de você dar qualquer sinal, a Vision confere se você é elegível à carta. Se não for, você não paga nada.</p>
    <div class="acts">
      <a class="btn b-cla" href="#cartas">__I_busca__ Ver cartas</a>
      <a class="btn b-out" href="#como">Como funciona</a>
    </div>
    <div class="chips">
      <a class="chip" href="#cartas" data-ir="imovel">__I_imovel__<b>__N_IM__</b><small>cartas de<br>imóveis</small></a>
      <a class="chip" href="#cartas" data-ir="veiculo">__I_veiculo__<b>__N_VE__</b><small>cartas de<br>veículos</small></a>
      <div class="chip">__I_grafico__<b>__TOTAL_CRED__</b><small>em crédito<br>disponível</small></div>
    </div>
  </div>
</section>

<div class="w">
  <div class="bens">
    <div class="bem"><i>__I_ok__</i><h3>Pré-análise sem custo</h3><p>Conferimos se você é elegível antes do sinal.</p></div>
    <div class="bem"><i>__I_relogio__</i><h3>Sem esperar sorteio</h3><p>A carta já foi contemplada: o crédito está liberado.</p></div>
    <div class="bem"><i>__I_olho__</i><h3>Custo total na tela</h3><p>Entrada, parcelas e custo final antes de você decidir.</p></div>
    <div class="bem"><i>__I_chave__</i><h3>Imóvel ou veículo</h3><p>Use o crédito na compra do bem, nas regras da administradora.</p></div>
  </div>
</div>

<section class="pre" id="preanalise">
  <div class="w">
    <div class="pre-box rv">
      <div>
        <span class="tag">Nosso diferencial</span>
        <h2 class="h2">Pré-análise <em>antes de qualquer pagamento</em></h2>
        <p class="sub">Antes de você negociar, dar sinal ou pagar a entrada, a Vision verifica se você é elegível à carta que escolheu. <b>Se você não for elegível, não tem nenhum custo.</b></p>
        <div class="pre-selo"><b>R$ 0</b><span>de custo se você<br>não for elegível</span></div><br>
        <a class="btn b-zap" href="__ZAP_PRE__" target="_blank" rel="noopener">__I_zap__ Quero minha pré-análise</a>
        <p class="pre-mini">A aprovação final da transferência é sempre da administradora do consórcio.</p>
      </div>
      <ul class="pre-lista">
        <li><i>__I_ok__</i><div><b>Transferência da cota</b><span>Se a cota pode ser transferida para o seu nome.</span></div></li>
        <li><i>__I_ok__</i><div><b>Renda compatível</b><span>Se a sua renda comporta as parcelas da carta.</span></div></li>
        <li><i>__I_ok__</i><div><b>Regras da administradora</b><span>Se você se enquadra nas exigências de quem administra o consórcio.</span></div></li>
        <li><i>__I_ok__</i><div><b>O bem que você quer comprar</b><span>Se o imóvel ou o veículo é aceito por essa carta.</span></div></li>
      </ul>
    </div>
  </div>
</section>

<section class="sec" id="cartas">
  <div class="w">
    <div class="cab rv">
      <span class="tag">Catálogo</span>
      <h2 class="h2">Cartas disponíveis <em>agora</em></h2>
      <p class="sub">__N_TOTAL__ cartas de imóveis e veículos, atualizadas __QUANDO__. Filtre pelo crédito, pela entrada e pela parcela que cabem no seu bolso.</p>
    </div>
    <div class="cat">
      <aside class="filtros" id="filtros" aria-label="Filtros">
        <div class="fh"><h3>__I_filtro__ Filtrar cartas</h3><button class="fecha-f" id="fecha-f" aria-label="Fechar filtros">__I_fechar__</button></div>
        <div class="fgrid">
        <div class="fg"><span class="lb">Tipo</span>
          <div class="segs">
            <button class="sg on" data-seg="">__I_todas__ Todas <span class="n" data-n=""></span></button>
            <button class="sg" data-seg="imovel">__I_imovel__ Imóvel <span class="n" data-n="imovel"></span></button>
            <button class="sg" data-seg="veiculo">__I_veiculo__ Veículo <span class="n" data-n="veiculo"></span></button>
          </div></div>
        <div class="fg"><span class="lb">Valor do crédito</span>
          <div class="dois"><input class="inp" id="cmin" inputmode="numeric" placeholder="De R$" aria-label="Crédito mínimo">
            <input class="inp" id="cmax" inputmode="numeric" placeholder="Até R$" aria-label="Crédito máximo"></div>
          <div class="atalhos">
            <button class="at" data-f="0-100000">Até 100 mil</button><button class="at" data-f="100000-300000">100 a 300 mil</button>
            <button class="at" data-f="300000-600000">300 a 600 mil</button><button class="at" data-f="600000-0">600 mil+</button>
          </div></div>
        <div class="fg"><label for="emax">Entrada até</label><input class="inp" id="emax" inputmode="numeric" placeholder="Qualquer valor"></div>
        <div class="fg"><label for="pmax">Parcela até</label><input class="inp" id="pmax" inputmode="numeric" placeholder="Qualquer valor"></div>
        <div class="fg"><label for="adm">Administradora</label><select class="inp" id="adm"><option value="">Todas</option>__OPC_ADM__</select></div>
        </div>
        <div class="fbase"><button class="btn b-lin b-sm limpar" id="limpar">Limpar filtros</button></div>
      </aside>
      <div>
        <div class="topo-l">
          <button class="btn b-lin b-sm abrir-f" id="abrir-f">__I_filtro__ Filtros <span id="nf"></span></button>
          <div class="q">__I_busca__<input class="inp" id="q" type="search" placeholder="Buscar por código ou administradora" aria-label="Buscar"></div>
          <select class="inp" id="ordem" aria-label="Ordenar">
            <option value="peso">Menor entrada sobre o crédito</option>
            <option value="entrada">Menor entrada</option>
            <option value="parcela">Menor parcela</option>
            <option value="credito-d">Maior crédito</option>
            <option value="credito-a">Menor crédito</option>
          </select>
        </div>
        <div class="conta"><span><b id="conta">0</b> cartas encontradas</span><span class="ilus">Clique em Detalhes para ver o custo total e as regras da carta.</span></div>
        <div class="j-aviso" id="j-aviso" hidden><span id="j-txt"></span> <button class="x" id="j-limpar">Limpar seleção e ver todas</button></div>
        <div class="tabela"><table class="tb"><thead><tr>
          <th>Código</th><th>Tipo</th><th>Administradora</th>
          <th class="n" data-o="credito-d">Crédito</th><th class="n" data-o="entrada">Entrada</th>
          <th class="n" data-o="parcela">Parcelas</th><th class="n">Custo total</th><th class="jt">Juntar</th><th></th>
        </tr></thead><tbody id="grade"></tbody></table></div>
        <div class="vazio" id="vazio" hidden><b>Nenhuma carta com esses filtros</b>Tente outra faixa de crédito ou limpe os filtros.</div>
        <button class="btn b-pri" id="mais" hidden></button>
      </div>
    </div>
  </div>
</section>
<div class="veu" id="veu"></div>

<section class="sec soft" id="como">
  <div class="w">
    <div class="cab rv"><span class="tag">Processo</span><h2 class="h2">Como funciona <em>a compra</em></h2>
      <p class="sub">Do primeiro contato ao crédito liberado, com um consultor do seu lado.</p></div>
    <div class="passos">
      <article class="passo rv"><div class="ft" style="background-image:url(img/escritorio-equipe.jpg);background-position:center 35%"><span>1</span></div>
        <div class="tx"><h3>Escolha a carta</h3><p>Ache a carta na tabela e chame um consultor no WhatsApp com o código.</p></div></article>
      <article class="passo rv"><div class="ft" style="background-image:url(img/passos/escolha.jpg)"><span>2</span></div>
        <div class="tx"><h3>Pré-análise sem custo</h3><p>Antes de qualquer pagamento, conferimos renda, regras e o bem que você quer comprar.</p></div></article>
      <article class="passo rv"><div class="ft" style="background-image:url(img/passos/documentos.jpg)"><span>3</span></div>
        <div class="tx"><h3>Sinal e transferência</h3><p>Só depois de elegível você dá o sinal. A administradora transfere a cota para o seu nome.</p></div></article>
      <article class="passo rv"><div class="ft" style="background-image:url(img/chaves.jpg)"><span>4</span></div>
        <div class="tx"><h3>Crédito liberado</h3><p>Com a cota no seu nome, você usa o crédito no imóvel ou no veículo.</p></div></article>
    </div>
  </div>
</section>

<section class="sec dark" id="vantagens">
  <div class="w">
    <div class="cab rv"><span class="tag">Vantagens</span><h2 class="h2">Por que carta <em>contemplada?</em></h2>
      <p class="sub">A diferença entre comprar com uma carta já contemplada e financiar no banco.</p></div>
    <div class="vs">
      <div class="vsc bom rv"><h3>Carta contemplada <small>Recomendado</small></h3><ul>
        <li>__I_ok__<div><b>Pré-análise antes do sinal</b><span>Com a Vision, você sabe se é elegível antes de pagar qualquer valor.</span></div></li>
        <li>__I_ok__<div><b>Sem juros de financiamento</b><span>O custo do consórcio é a taxa de administração, já dentro das parcelas.</span></div></li>
        <li>__I_ok__<div><b>Crédito já liberado</b><span>Sem esperar sorteio nem dar lance.</span></div></li>
        <li>__I_ok__<div><b>Custo total conhecido</b><span>Entrada mais parcelas: você sabe quanto vai pagar no fim.</span></div></li>
        <li>__I_ok__<div><b>Imóvel ou veículo</b><span>Use o crédito para comprar o bem, conforme as regras da administradora.</span></div></li>
      </ul></div>
      <div class="vsc rv"><h3>Financiamento bancário</h3><ul>
        <li>__I_x__<div><b>Juros sobre o saldo</b><span>O valor final pago costuma ficar bem acima do valor financiado.</span></div></li>
        <li>__I_x__<div><b>Seguros e tarifas</b><span>Custos extras que se somam às parcelas.</span></div></li>
        <li>__I_x__<div><b>Custo final menos claro</b><span>Muda conforme taxa, prazo e encargos do contrato.</span></div></li>
        <li>__I_x__<div><b>Análise do banco</b><span>A aprovação depende da política de crédito de cada banco.</span></div></li>
      </ul></div>
    </div>
  </div>
</section>

<section class="sec" id="sobre">
  <div class="w">
    <div class="sobre">
      <div class="ft rv" role="img" aria-label="Vista aérea do centro de Passos, MG" style="background-image:url(img/passos-cidade.jpg);background-position:center"><span>Passos · MG — onde fica o nosso escritório</span><span class="credito">Foto: Enio1966 · <a href="https://commons.wikimedia.org/wiki/File:Passos_-_Regi%C3%A3o_central_de_Passos,_com_Pra%C3%A7a_da_Matriz_(no_centro).jpg" target="_blank" rel="noopener">Wikimedia Commons</a> · <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a></span></div>
      <div class="rv">
        <span class="tag">Quem somos</span>
        <h2 class="h2">Crédito não é favor. <em>É estratégia.</em></h2>
        <p class="sub">A Vision é uma assessoria de crédito com escritório em Passos, no Sudoeste de Minas Gerais. Trabalhamos com crédito empresarial e com cartas de consórcio contempladas, ajudando cada cliente a encontrar a opção que cabe no bolso e no plano.</p>
        <p class="sub">Selecionamos as cartas, fazemos a pré-análise antes de qualquer pagamento, mostramos o custo real de cada uma e acompanhamos a transferência até o crédito estar liberado no seu nome.</p>
        <div class="dados-v">
          <div><b>Pré-análise</b><span>Elegibilidade conferida antes do sinal.</span></div>
          <div><b>Transparência</b><span>Custo total na tela, sem letra miúda.</span></div>
          <div><b>Atendimento próximo</b><span>Você fala direto com um consultor.</span></div>
        </div>
      </div>
    </div>
    <div class="equipe">__EQUIPE__</div>
  </div>
</section>

<section class="sec dark" id="parceiro">
  <div class="w parc">
    <div class="rv">
      <span class="tag">Seja parceiro</span>
      <h2 class="h2">Venda cartas contempladas <em>com a Vision</em></h2>
      <p class="sub">Para corretores, lojas de veículos, correspondentes e consultores que querem oferecer crédito contemplado aos seus clientes.</p>
      <ul class="vant">
        <li><i>__I_lista__</i><div><b>Catálogo atualizado todos os dias</b><span>Centenas de cartas de imóveis e veículos para oferecer.</span></div></li>
        <li><i>__I_grafico__</i><div><b>Remuneração por negócio fechado</b><span>As condições são apresentadas no primeiro contato.</span></div></li>
        <li><i>__I_apoio__</i><div><b>Suporte da nossa equipe</b><span>Ajudamos na escolha da carta e na transferência.</span></div></li>
      </ul>
    </div>
    <form class="form rv" id="form-parc" novalidate>
      <h3>Quero ser parceiro</h3>
      <p>Preencha os dados e a nossa equipe entra em contato.</p>
      <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="fr">
        <div class="fc"><label for="f-nome">Nome completo <i>*</i></label><input class="inp" id="f-nome" name="Nome" required autocomplete="name"></div>
        <div class="fc"><label for="f-zap">WhatsApp <i>*</i></label><input class="inp" id="f-zap" name="WhatsApp" required inputmode="tel" autocomplete="tel" placeholder="(35) 99999-9999"></div>
      </div>
      <div class="fc"><label for="f-mail">E-mail <i>*</i></label><input class="inp" id="f-mail" name="E-mail" type="email" required autocomplete="email"></div>
      <div class="fr">
        <div class="fc"><label for="f-cid">Cidade <i>*</i></label><input class="inp" id="f-cid" name="Cidade" required autocomplete="address-level2"></div>
        <div class="fc"><label for="f-uf">Estado <i>*</i></label><select class="inp" id="f-uf" name="UF" required><option value="">Selecione</option>__OPC_UF__</select></div>
      </div>
      <div class="fr">
        <div class="fc"><label for="f-atu">Você atua como <i>*</i></label><select class="inp" id="f-atu" name="Atuação" required><option value="">Selecione</option>
          <option>Corretor de imóveis</option><option>Loja de veículos</option><option>Correspondente bancário</option>
          <option>Consultor financeiro ou de crédito</option><option>Despachante</option><option>Outro</option></select></div>
        <div class="fc"><label for="f-emp">Empresa</label><input class="inp" id="f-emp" name="Empresa" autocomplete="organization"></div>
      </div>
      <div class="fc"><label for="f-msg">Mensagem</label><textarea class="inp" id="f-msg" name="Mensagem" placeholder="Conte um pouco sobre os seus clientes ou a sua região"></textarea></div>
      <label class="ok-lgpd"><input type="checkbox" id="f-ok" required> Autorizo a Vision a usar estes dados para entrar em contato comigo sobre a parceria.</label>
      <button class="btn b-pri" type="submit" id="f-env">Enviar cadastro</button>
      <div class="msg-f" id="f-msg-r" role="status" aria-live="polite"></div>
    </form>
  </div>
</section>

<section class="sec soft" id="duvidas">
  <div class="w">
    <div class="cab rv"><span class="tag">Dúvidas</span><h2 class="h2">Perguntas <em>frequentes</em></h2></div>
    <div class="faq">__FAQ__</div>
  </div>
</section>

<section class="final">
  <div class="bg" style="background-image:url(img/hero-casa.jpg)"></div>
  <div class="w rv">
    <h2>Pronto para sair do aluguel ou trocar de carro?</h2>
    <p>Fale com um consultor e faça a sua pré-análise. Se você não for elegível, não paga nada.</p>
    <div class="acts">
      <a class="btn b-zap" href="__ZAP_GERAL__" target="_blank" rel="noopener">__I_zap__ Falar no WhatsApp</a>
      <a class="btn b-out" href="#cartas">Ver cartas</a>
    </div>
  </div>
</section>

<footer>
  <div class="w">
    <div class="rg">
      <div><a class="logo" href="#topo" style="margin-bottom:16px"><img src="__LOGO__" alt=""><b>VISION</b></a>
        <p>__ENDERECO__</p><p style="margin-top:6px">CNPJ __CNPJ__</p></div>
      <div><h4>Navegação</h4><a href="#cartas">Cartas</a><a href="#preanalise">Pré-análise</a><a href="#como">Como funciona</a><a href="#sobre">Quem somos</a><a href="#parceiro">Seja parceiro</a><a href="#duvidas">Dúvidas</a></div>
      <div><h4>Atendimento</h4>__CONS_LINKS__<p style="margin-top:6px">__HORARIO__</p></div>
      <div><h4>Redes</h4><a href="https://instagram.com/__INSTA__" target="_blank" rel="noopener">Instagram @__INSTA__</a></div>
    </div>
    <p class="legal">A Vision não é administradora de consórcio nem instituição financeira. Intermediamos a negociação de cotas de consórcio já contempladas; a transferência da cota depende da análise e da aprovação da administradora. A pré-análise da Vision é feita antes de qualquer pagamento e não substitui a aprovação final da administradora. As cartas saem da lista ao longo do dia e a disponibilidade é confirmada no momento da reserva. O custo total é a soma da entrada com as parcelas restantes; a taxa de transferência da administradora é cobrada à parte. Imagens meramente ilustrativas. Foto de Passos: Enio1966, Wikimedia Commons, CC BY-SA 4.0. © Vision · Passos/MG</p>
  </div>
</footer>

<a class="zapf" href="__ZAP_GERAL__" target="_blank" rel="noopener" aria-label="Falar no WhatsApp">__I_zap__</a>

<div class="barra" id="barra" role="region" aria-label="Cartas selecionadas">
  <div class="t"><b id="b-n">0 cartas</b> · <span id="b-a"></span> · crédito <b id="b-c">R$ 0</b><br>entrada <span id="b-e">R$ 0</span> · parcelas somadas <span id="b-p">R$ 0</span>/mês
    <small class="b-regra" id="b-regra">Só dá para juntar cartas da mesma administradora e do mesmo tipo.</small></div>
  <div class="b-acs"><button class="x" id="b-x">limpar seleção</button></div>
  <a class="btn b-zap b-sm" id="b-zap" target="_blank" rel="noopener">__I_zap__ Pedir no WhatsApp</a>
</div>

<dialog id="dlg" aria-label="Detalhes da carta"></dialog>

<script>
const CFG = __CFG__;
const REGRAS = __REGRAS__;
const CARTAS = __CARTAS__;
__JS__
</script>
</body>
</html>
"""

JS = r"""
{
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const brl = n => 'R$ ' + Math.round(n).toLocaleString('pt-BR');
const brl2 = n => 'R$ ' + n.toLocaleString('pt-BR', {minimumFractionDigits: 2, maximumFractionDigits: 2});
const num = s => +String(s).replace(/\D/g, '') || 0;
const ROT = {imovel: 'Imóvel', veiculo: 'Veículo'};
const ICO = CFG.ico;
const zapUrl = (fone, txt) => 'https://wa.me/' + fone + '?text=' + encodeURIComponent(txt);
const linhaParc = c => c.parc ? c.parc : c.parcelas + 'x ' + brl2(c.valorParcela);
const msgCarta = (nome, c) => 'Olá, ' + nome + '! Tenho interesse na carta ' + c.cod + ' (' + ROT[c.seg] + ' · ' + c.adm +
  '): crédito ' + brl(c.credito) + ', entrada ' + brl(c.entradaFinal) + ', ' + linhaParc(c) + '. Ela ainda está disponível? Quero fazer a pré-análise.';
const JUNTA = new Set();
const baseJunta = () => { const k = JUNTA.values().next().value; return k ? CARTAS.find(x => x.cod === k) : null; };
const podeJuntar = c => { const b = baseJunta(); return !b || JUNTA.has(c.cod) || (c.adm === b.adm && c.seg === b.seg); };

/* topo */
const nav = $('#nav');
const sol = () => nav.classList.toggle('sol', scrollY > 30);
addEventListener('scroll', sol, {passive: true}); sol();
$('#hamb').onclick = () => nav.classList.toggle('ab');
$$('.menu a').forEach(a => a.addEventListener('click', () => nav.classList.remove('ab')));

/* filtros */
const F = {seg: '', cmin: 0, cmax: 0, emax: 0, pmax: 0, adm: '', q: '', ordem: 'peso'};
const LOTE = 30; let mostra = LOTE;
const ORD = {
  peso: (a, b) => a.peso - b.peso, entrada: (a, b) => a.entradaFinal - b.entradaFinal,
  parcela: (a, b) => a.valorParcela - b.valorParcela, 'credito-d': (a, b) => b.credito - a.credito,
  'credito-a': (a, b) => a.credito - b.credito,
};
const passa = (c, ignora) =>
  (ignora === 'seg' || !F.seg || c.seg === F.seg) &&
  (!F.cmin || c.credito >= F.cmin) && (!F.cmax || c.credito <= F.cmax) &&
  (!F.emax || c.entradaFinal <= F.emax) && (!F.pmax || c.valorParcela <= F.pmax) &&
  (!F.adm || c.adm === F.adm) &&
  (!F.q || (c.cod + ' ' + c.adm).toLowerCase().includes(F.q));

function cartao(c) {
  const p = CFG.equipe[0];
  return '<tr>' +
    '<td class="cod-c"><span class="cod">' + c.cod + '</span></td>' +
    '<td class="tp-c"><span class="tp">' + ICO[c.seg] + ROT[c.seg] + '</span></td>' +
    '<td data-l="Administradora" class="adm-t">' + esc(c.adm) + '</td>' +
    '<td data-l="Crédito" class="n"><span class="vc">' + brl(c.credito) + '</span></td>' +
    '<td data-l="Entrada" class="n"><span class="vb">' + brl(c.entradaFinal) + '</span></td>' +
    '<td data-l="Parcelas" class="n pc">' + c.parcelas + 'x ' + brl2(c.valorParcela) + (c.parc ? '<span class="escl">escalonada</span>' : '') + '</td>' +
    '<td data-l="Custo total" class="n"><span class="vb">' + brl(c.custoTotal) + '</span></td>' +
    (() => { const off = podeJuntar(c) ? '' : ' disabled';
      return '<td class="jt' + (off ? ' off' : '') + '"' + (off ? ' title="Só dá para juntar cartas de ' + esc(regraTxt(baseJunta())) + '"' : '') +
        '><input type="checkbox" data-junta="' + c.cod + '" aria-label="Juntar a carta ' + c.cod + ' com outras"' + (JUNTA.has(c.cod) ? ' checked' : '') + off + '></td>'; })() +
    '<td class="ac"><div class="acw"><button class="btn b-pri b-sm" data-abre="' + c.cod + '">Detalhes</button>' +
      '<a class="btn b-zap b-sm" href="' + zapUrl(p.fone, msgCarta(p.nome.split(' ')[0], c)) + '" target="_blank" rel="noopener" aria-label="WhatsApp sobre a carta ' + c.cod + '">' + ICO.zap + '</a></div></td>' +
  '</tr>';
}

function render() {
  const r = CARTAS.filter(c => passa(c)).sort(ORD[F.ordem]);
  $('#conta').textContent = r.length.toLocaleString('pt-BR');
  $('#grade').innerHTML = r.slice(0, mostra).map(cartao).join('');
  $('#vazio').hidden = r.length > 0;
  const m = $('#mais'); m.hidden = r.length <= mostra;
  m.textContent = 'Carregar mais ' + Math.min(LOTE, r.length - mostra) + ' de ' + Math.max(0, r.length - mostra) + ' cartas';
  const nIgn = CARTAS.filter(c => passa(c, 'seg'));
  $$('.sg .n').forEach(s => { const k = s.dataset.n; s.textContent = (k ? nIgn.filter(c => c.seg === k).length : nIgn.length).toLocaleString('pt-BR'); });
  const ativos = [F.cmin || F.cmax, F.emax, F.pmax, F.adm, F.seg].filter(Boolean).length;
  $('#nf').textContent = ativos ? '(' + ativos + ')' : '';
}
const reset = () => { mostra = LOTE; render(); };
$('#mais').onclick = () => { mostra += LOTE; render(); };

$$('.sg').forEach(b => b.onclick = () => { F.seg = b.dataset.seg; $$('.sg').forEach(x => x.classList.toggle('on', x === b)); reset(); });
const campoNum = (id, k) => $(id).addEventListener('input', e => {
  const v = num(e.target.value); F[k] = v; e.target.value = v ? v.toLocaleString('pt-BR') : '';
  if (k === 'cmin' || k === 'cmax') $$('.at').forEach(a => a.classList.remove('on'));
  reset();
});
campoNum('#cmin', 'cmin'); campoNum('#cmax', 'cmax'); campoNum('#emax', 'emax'); campoNum('#pmax', 'pmax');
$$('.at').forEach(a => a.onclick = () => {
  const ligado = a.classList.contains('on');
  $$('.at').forEach(x => x.classList.remove('on'));
  const [mn, mx] = ligado ? [0, 0] : a.dataset.f.split('-').map(Number);
  if (!ligado) a.classList.add('on');
  F.cmin = mn; F.cmax = mx;
  $('#cmin').value = mn ? mn.toLocaleString('pt-BR') : ''; $('#cmax').value = mx ? mx.toLocaleString('pt-BR') : '';
  reset();
});
$('#adm').onchange = e => { F.adm = e.target.value; reset(); };
$('#q').addEventListener('input', e => { F.q = e.target.value.trim().toLowerCase(); reset(); });
const marcaOrdem = () => $$('.tb th[data-o]').forEach(t => t.classList.toggle('on', t.dataset.o === F.ordem));
$('#ordem').onchange = e => { F.ordem = e.target.value; marcaOrdem(); reset(); };
$$('.tb th[data-o]').forEach(t => t.onclick = () => { F.ordem = t.dataset.o; $('#ordem').value = F.ordem; marcaOrdem(); reset(); });
$('#limpar').onclick = () => {
  Object.assign(F, {seg: '', cmin: 0, cmax: 0, emax: 0, pmax: 0, adm: ''});
  ['#cmin', '#cmax', '#emax', '#pmax'].forEach(s => $(s).value = ''); $('#adm').value = '';
  $$('.at').forEach(x => x.classList.remove('on'));
  $$('.sg').forEach((x, i) => x.classList.toggle('on', i === 0)); reset();
};
const filt = $('#filtros'), veu = $('#veu');
const abreF = on => { filt.classList.toggle('ab', on); veu.classList.toggle('on', on); };
$('#abrir-f').onclick = () => abreF(true); $('#fecha-f').onclick = () => abreF(false); veu.onclick = () => abreF(false);
$$('[data-ir]').forEach(a => a.addEventListener('click', () => { const b = $('.sg[data-seg="' + a.dataset.ir + '"]'); if (b) b.click(); }));

/* detalhe */
const dlg = $('#dlg');
const porCod = cod => CARTAS.find(c => c.cod === cod);
function abrir(cod, semHash) {
  const c = porCod(cod); if (!c) return;
  const regras = c.r === undefined ? '' : REGRAS[c.r];
  const url = location.href.split('#')[0] + '#carta-' + c.cod;
  dlg.innerHTML =
    '<div class="dt"><div class="tt"><small>' + ROT[c.seg] + ' · ' + esc(c.adm) + ' · ' + c.cod + '</small>' +
    '<b>' + brl(c.credito) + '</b></div><button class="fecha" aria-label="Fechar">' + ICO.fechar + '</button></div>' +
    '<div class="dc">' +
      '<div class="ln big"><span>Entrada</span><b>' + brl(c.entradaFinal) + '</b></div>' +
      '<div class="ln"><span>Parcelas</span><b>' + esc(linhaParc(c)) + '</b></div>' +
      '<div class="ln"><span>Total das parcelas</span><b>' + brl(c.parcelasTotal) + '</b></div>' +
      '<div class="ln big"><span>Custo total</span><b>' + brl(c.custoTotal) + '</b></div>' +
      (c.taxa ? '<div class="ln"><span>Taxa de transferência</span><b>' + brl2(c.taxa) + '</b></div>' : '') +
      '<p class="nota pre-n"><b>Pré-análise sem custo:</b> antes de qualquer sinal ou entrada, conferimos se você pode assumir esta carta (transferência, renda, regras da administradora e o bem que você quer comprar). Se você não for elegível, não paga nada.</p>' +
      '<p class="nota">O custo total soma a entrada e todas as parcelas restantes. A taxa de transferência é cobrada pela administradora, à parte. A disponibilidade é confirmada no momento da reserva.</p>' +
      (regras ? '<details class="regras"><summary>Regras de uso da administradora</summary><pre>' + esc(regras) + '</pre></details>'
              : '<p class="nota">Regras de uso desta administradora: confirme com o consultor antes de fechar.</p>') +
      '<div class="cons">' + CFG.equipe.map(p => '<a class="btn b-zap" target="_blank" rel="noopener" href="' +
        zapUrl(p.fone, msgCarta(p.nome.split(' ')[0], c)) + '">' + ICO.zap + ' Falar com ' + esc(p.nome.split(' ')[0]) + '</a>').join('') + '</div>' +
      '<div class="comp"><button class="btn b-lin b-sm" id="copiar">' + ICO.compart + ' Copiar link</button>' +
      '<a class="btn b-lin b-sm" target="_blank" rel="noopener" href="https://wa.me/?text=' + encodeURIComponent('Olha essa carta contemplada: ' + ROT[c.seg] + ', crédito ' + brl(c.credito) + ', entrada ' + brl(c.entradaFinal) + ' — ' + url) + '">' + ICO.zap + ' Enviar para alguém</a></div>' +
      '<div class="aviso" id="aviso"></div>' +
    '</div>';
  dlg.querySelector('.fecha').onclick = () => dlg.close();
  dlg.querySelector('#copiar').onclick = async () => {
    try { await navigator.clipboard.writeText(url); $('#aviso').textContent = 'Link copiado.'; }
    catch (e) { $('#aviso').textContent = url; }
  };
  if (!dlg.open) dlg.showModal();
  if (!semHash) history.replaceState(null, '', '#carta-' + c.cod);
}
dlg.addEventListener('close', () => { if (location.hash.startsWith('#carta-')) history.replaceState(null, '', location.pathname + location.search); });
dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
document.addEventListener('click', e => { const a = e.target.closest('[data-abre]'); if (a) abrir(a.dataset.abre); });
document.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.matches('.ft[data-abre]')) abrir(e.target.dataset.abre); });
const abrePeloHash = () => { const m = location.hash.match(/^#carta-(.+)$/); if (m) abrir(decodeURIComponent(m[1]), true); };
addEventListener('hashchange', abrePeloHash);

/* juntar cartas: só da mesma administradora e do mesmo tipo (imóvel/veículo).
   Ao marcar a primeira, a tabela passa a mostrar só as cartas que podem ser
   juntadas com ela; ao limpar, os filtros de antes voltam. */
let filtrosAntes = null;
const regraTxt = c => ROT[c.seg].toLowerCase() + ' da ' + c.adm;
function avisoJunta(alerta) {
  const r = $('#b-regra'); r.classList.toggle('alerta', !!alerta);
  r.textContent = alerta || 'Só dá para juntar cartas da mesma administradora e do mesmo tipo.';
}
function atualizaCaixas() {
  const base = baseJunta();
  $$('[data-junta]').forEach(i => {
    const c = porCod(i.dataset.junta), ok = podeJuntar(c), td = i.closest('td');
    i.disabled = !ok; td.classList.toggle('off', !ok);
    td.title = ok ? '' : 'Só dá para juntar cartas de ' + regraTxt(base);
  });
}
const CAMPOS = {cmin: '#cmin', cmax: '#cmax', emax: '#emax', pmax: '#pmax'};
function marcaFiltrosNaTela() {
  $$('.sg').forEach(x => x.classList.toggle('on', x.dataset.seg === F.seg));
  $('#adm').value = F.adm; $('#q').value = F.q;
  Object.entries(CAMPOS).forEach(([k, sel]) => { $(sel).value = F[k] ? F[k].toLocaleString('pt-BR') : ''; });
  $$('.at').forEach(a => a.classList.toggle('on', a.dataset.f === F.cmin + '-' + F.cmax));
}
function filtroDaJuncao(c) {
  // guarda todos os filtros do cliente e mostra todas as cartas que podem
  // ser juntadas com a escolhida, sem limite de crédito, entrada ou parcela
  if (!filtrosAntes) filtrosAntes = {seg: F.seg, adm: F.adm, cmin: F.cmin, cmax: F.cmax, emax: F.emax, pmax: F.pmax, q: F.q};
  Object.assign(F, {seg: c.seg, adm: c.adm, cmin: 0, cmax: 0, emax: 0, pmax: 0, q: ''});
  marcaFiltrosNaTela();
  $('#j-txt').textContent = 'Mostrando só cartas de ' + regraTxt(c) + ', que podem ser juntadas com a carta ' + c.cod + '.';
  $('#j-aviso').hidden = false;
  reset();
  $('#j-aviso').scrollIntoView({behavior: 'smooth', block: 'start'});
}
function desfazFiltroDaJuncao() {
  $('#j-aviso').hidden = true;
  if (!filtrosAntes) return;
  Object.assign(F, filtrosAntes); filtrosAntes = null;
  marcaFiltrosNaTela(); reset();
}
document.addEventListener('change', e => {
  const k = e.target.dataset.junta; if (!k) return;
  const c = porCod(k);
  if (e.target.checked && !podeJuntar(c)) {
    e.target.checked = false;
    avisoJunta('A carta ' + k + ' é de ' + regraTxt(c) + '. Só dá para juntar cartas de ' + regraTxt(baseJunta()) + '.');
    return;
  }
  const primeira = e.target.checked && JUNTA.size === 0;
  e.target.checked ? JUNTA.add(k) : JUNTA.delete(k);
  avisoJunta(); barra();
  if (primeira) filtroDaJuncao(c);
  else if (!JUNTA.size) desfazFiltroDaJuncao();
  else atualizaCaixas();
});
function barra() {
  const cs = [...JUNTA].map(porCod).filter(Boolean);
  const on = cs.length > 0;
  $('#barra').classList.toggle('on', on); document.body.classList.toggle('junta-on', on);
  if (!on) return;
  const s = k => cs.reduce((t, c) => t + c[k], 0);
  $('#b-n').textContent = cs.length + (cs.length === 1 ? ' carta' : ' cartas');
  $('#b-a').textContent = ROT[cs[0].seg] + ' · ' + cs[0].adm;
  $('#b-c').textContent = brl(s('credito')); $('#b-e').textContent = brl(s('entradaFinal'));
  $('#b-p').textContent = brl(s('valorParcela'));
  const p = CFG.equipe[0];
  $('#b-zap').href = zapUrl(p.fone, 'Olá, ' + p.nome.split(' ')[0] + '! Quero juntar estas cartas de ' + regraTxt(cs[0]) + ': ' + cs.map(c => c.cod).join(', ') +
    '. Crédito somado ' + brl(s('credito')) + ', entrada somada ' + brl(s('entradaFinal')) + '. Estão disponíveis? Quero fazer a pré-análise.');
}
const limpaJuncao = () => { JUNTA.clear(); $$('[data-junta]').forEach(i => i.checked = false); avisoJunta(); barra(); desfazFiltroDaJuncao(); };
$('#b-x').onclick = limpaJuncao;
$('#j-limpar').onclick = limpaJuncao;

/* formulário de parceiro */
const form = $('#form-parc'), rf = $('#f-msg-r');
$('#f-zap').addEventListener('input', e => {
  const d = e.target.value.replace(/\D/g, '').slice(0, 11);
  e.target.value = d.length > 6 ? '(' + d.slice(0, 2) + ') ' + d.slice(2, d.length - 4) + '-' + d.slice(-4)
    : d.length > 2 ? '(' + d.slice(0, 2) + ') ' + d.slice(2) : d;
});
const erro = (txt, el) => { rf.className = 'msg-f er'; rf.textContent = txt; if (el) el.focus(); };
form.addEventListener('submit', async e => {
  e.preventDefault();
  rf.className = 'msg-f'; rf.textContent = '';
  const faltando = [...form.querySelectorAll('[required]')].filter(i => i.type === 'checkbox' ? !i.checked : !i.value.trim());
  if (faltando.length) return erro('Preencha os campos com * e marque a autorização.', faltando[0]);
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test($('#f-mail').value.trim())) return erro('Confira o e-mail.', $('#f-mail'));
  if ($('#f-zap').value.replace(/\D/g, '').length < 10) return erro('Confira o WhatsApp com DDD.', $('#f-zap'));
  const dados = {};
  new FormData(form).forEach((v, k) => { dados[k] = String(v).trim(); });
  if (dados._honey) return;
  delete dados._honey;
  const btn = $('#f-env'); btn.disabled = true; btn.textContent = 'Enviando...';
  try {
    const r = await fetch(CFG.form, {method: 'POST', headers: {'Content-Type': 'application/json', 'Accept': 'application/json'},
      body: JSON.stringify(Object.assign({_subject: 'Novo parceiro pelo site — ' + dados['Nome'], _template: 'table', _captcha: 'false'}, dados))});
    const j = await r.json().catch(() => ({}));
    if (!r.ok || String(j.success) === 'false') throw new Error('envio');
    form.reset(); $('#f-uf').value = 'MG'; rf.className = 'msg-f ok';
    rf.textContent = 'Cadastro enviado! Nossa equipe vai entrar em contato pelo WhatsApp ou e-mail.';
  } catch (err) {
    const txt = 'Olá! Quero ser parceiro da Vision. ' + Object.entries(dados).filter(([, v]) => v).map(([k, v]) => k + ': ' + v).join(' · ');
    rf.className = 'msg-f er';
    rf.innerHTML = 'Não conseguimos enviar agora. <a href="' + esc(zapUrl(CFG.equipe[0].fone, txt)) + '" target="_blank" rel="noopener"><b>Envie pelo WhatsApp</b></a> que respondemos por lá.';
  } finally { btn.disabled = false; btn.textContent = 'Enviar cadastro'; }
});

/* entrada ao rolar */
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('vis'); io.unobserve(e.target); } }), {threshold: .12});
$$('.rv').forEach(el => io.observe(el));

render(); abrePeloHash();
}
"""


def zap(fone, texto=""):
    return f"https://wa.me/{fone}" + (f"?text={quote(texto)}" if texto else "")


def pessoa(p):
    nome = E(p["nome"])
    primeiro = E(p["nome"].split()[0])
    ini = "".join(w[0] for w in p["nome"].split()[:2]).upper()
    ft = (f'<div class="ft" role="img" aria-label="{nome}" style="background-image:url({p["foto"]})"></div>'
          if p.get("foto") else f'<div class="ft">{E(ini)}</div>')
    return (f'<article class="pes rv">{ft}<div class="tx"><h3>{nome}</h3>'
            f'<small>{E(p.get("cargo") or "Consultor")}</small>'
            f'<a class="btn b-zap b-sm" target="_blank" rel="noopener" '
            f'href="{zap(p["fone"], "Olá, " + p["nome"].split()[0] + "! Vim pelo site das cartas contempladas.")}">'
            f'{ICO["zap"]} Falar com {primeiro}</a></div></article>')


def montar(ctx):
    """ctx: cartas (lista), cartas_json, regras_json, cfg, equipe, logo, quando, email_form."""
    cartas, cfg, equipe = ctx["cartas"], ctx["cfg"], ctx["equipe"]
    im = sum(c["seg"] == "imovel" for c in cartas)
    ve = sum(c["seg"] == "veiculo" for c in cartas)
    total = sum(c["credito"] for c in cartas)
    total_txt = (f"R$ {total / 1e9:.1f} bi".replace(".", ",") if total >= 1e9
                 else f"R$ {round(total / 1e6)} mi")
    adms = sorted({c["adm"] for c in cartas})
    perguntas = [PERGUNTA_PRE, PERGUNTA_JUNTA] + list(cfg.get("faq") or [])
    faq = "".join(f'<details><summary>{E(q["p"])}</summary><p>{E(q["r"])}</p></details>'
                  for q in perguntas)
    insta = (cfg.get("instagram") or "").lstrip("@")
    principal = equipe[0]
    js_cfg = {
        "equipe": [{"nome": p["nome"], "fone": p["fone"]} for p in equipe],
        "form": "https://formsubmit.co/ajax/" + ctx["email_form"],
        "ico": {k: ICO[k] for k in ("imovel", "veiculo", "zap", "fechar", "compart")},
    }
    milhar = lambda n: f"{n:,}".replace(",", ".")
    trocas = {
        "__LOGO__": ctx["logo"],
        "__QUANDO__": E(ctx["quando"]),
        "__N_IM__": milhar(im), "__N_VE__": milhar(ve), "__N_TOTAL__": milhar(len(cartas)),
        "__TOTAL_CRED__": total_txt,
        "__OPC_ADM__": "".join(f'<option value="{E(a)}">{E(a)}</option>' for a in adms),
        "__OPC_UF__": "".join(f"<option{' selected' if u == 'MG' else ''}>{u}</option>" for u in UFS),
        "__EQUIPE__": "".join(pessoa(p) for p in equipe),
        "__FAQ__": faq,
        "__ZAP_PRE__": E(zap(principal["fone"], "Olá! Vim pelo site e quero fazer a pré-análise para saber se sou elegível a uma carta contemplada.")),
        "__ZAP_GERAL__": E(zap(principal["fone"], "Olá! Vim pelo site e quero ajuda para escolher uma carta contemplada.")),
        "__ENDERECO__": E(cfg.get("endereco", "")),
        "__CNPJ__": E(cfg.get("cnpj", "")),
        "__HORARIO__": E(cfg.get("horario", "")),
        "__INSTA__": E(insta),
        "__CONS_LINKS__": "".join(f'<a href="{zap(p["fone"])}" target="_blank" rel="noopener">{E(p["nome"])}</a>'
                                  for p in equipe),
    }
    for k, v in ICO.items():
        trocas[f"__I_{k}__"] = v
    out = HTML
    # casca primeiro; CSS, JS e dados por último, para que nenhum texto
    # vindo deles passe por outra troca
    for k, v in trocas.items():
        out = out.replace(k, v)
    out = out.replace("__CSS__", CSS).replace("__JS__", JS)
    out = out.replace("__CFG__", json.dumps(js_cfg, ensure_ascii=False))
    out = out.replace("__REGRAS__", ctx["regras_json"]).replace("__CARTAS__", ctx["cartas_json"])
    return out
