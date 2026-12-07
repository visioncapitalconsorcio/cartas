"""
Layout do site do cliente final — identidade Vision.

Escuro e sóbrio: preto intercalado com cinza, luz radial no fundo, foto
colorida escurecida com sombreado preto, valores em degradê metálico, tudo
em Montserrat, cantos retos, sem sombra. O catálogo (filtros, lista,
detalhe da carta) reaproveita o JS do site do parceiro; aqui fica só a casca
e o que é novo: capa com fotos que trocam sozinhas, números que contam,
cartas em destaque correndo na tela, institucional, equipe e contato.

Textos institucionais: só fatos que a Vision confirmou (cidade, endereço,
CNPJ, horário). Nada de "X anos de mercado" ou "mil clientes" inventados.
"""
import html as H
import json, os

E = H.escape

CSS = r"""
  :root{
    --preto:#0b0b0c; --g900:#0f0f10; --g850:#161616; --g800:#1c1c1c;
    --g700:#2b2b2b; --g600:#3d3d3d; --cinza1:#26272b; --cinza2:#34353a;
    --cinza3:#45464b; --t1:#f3f2ee; --t2:#bdbdbd; --t3:#8a8a8a;
    --metal:linear-gradient(90deg,#f5f5f6 0%,#f5f5f6 30%,#c4c5c9 60%,#85868c 100%);
    --luz-p:radial-gradient(circle at 85% 85%,#2e2f33 0%,#151517 38%,#0b0b0c 70%);
    --luz-c:radial-gradient(circle at 15% 20%,#5a5b61 0%,#3a3b40 40%,#26272b 80%);
    --sombra-foto:linear-gradient(to top,#000000e6 0%,#0000008c 45%,#00000066 100%);
    /* variáveis que o catálogo herdado usa */
    --tinta:#f3f2ee; --papel:#161616; --nevoa:#1c1c1c; --linha:#2f3034;
    --linha2:#232327; --zap:#f3f2ee; --zap-esc:#ffffff;
    --sans:'Montserrat',system-ui,-apple-system,sans-serif;
    --mono:'Montserrat',system-ui,sans-serif;
  }
  html{scroll-behavior:smooth;scroll-padding-top:72px}
  body{background:var(--preto);color:var(--t1);font-family:var(--sans)}
  /* identidade: cantos retos e nada de sombra projetada */
  *:not(.selo i):not(.marca-f i):not(.ponto){border-radius:0!important}
  dialog{box-shadow:none!important}
  a{color:inherit}
  .metal{background:var(--metal);-webkit-background-clip:text;
    background-clip:text;color:transparent}
  .rotulo{font-weight:600;font-size:11px;letter-spacing:.32em;
    text-transform:uppercase;color:var(--t2)}
  .wrap{max-width:1280px;margin:0 auto;padding:0 28px}
  section.s{padding:110px 0;position:relative;overflow:hidden}
  section.s.preto{background:var(--luz-p)}
  section.s.cinza{background:var(--luz-c)}
  h2.tit{font-size:clamp(30px,4.2vw,54px);font-weight:600;line-height:1.08;
    letter-spacing:-.01em;margin:16px 0 22px;max-width:18ch}
  h2.tit em{font-style:italic;font-weight:700}
  .fio{display:inline-block;width:48px;height:1.5px;background:var(--t1);
    vertical-align:middle;margin-right:14px}
  .lead{font-size:17px;line-height:1.7;color:var(--t2);max-width:58ch}
  .lead b{color:var(--t1);font-weight:700}

  .btn{display:inline-flex;align-items:center;gap:10px;padding:16px 26px;
    font-weight:700;font-size:13px;letter-spacing:.16em;text-transform:uppercase;
    text-decoration:none;border:1.5px solid var(--t1);transition:.2s;cursor:pointer}
  .btn.cheio{background:#fff;color:#0b0b0c;border-color:#fff}
  .btn.cheio:hover{background:transparent;color:#fff}
  .btn.vazio{color:var(--t1);background:transparent}
  .btn.vazio:hover{background:var(--t1);color:#0b0b0c}
  .btn svg{width:18px;height:18px}

  /* ---------- navegação ---------- */
  .nav{position:fixed;inset:0 0 auto 0;z-index:50;transition:.3s;
    border-bottom:1px solid transparent}
  .nav.solida{background:#0b0b0cf2;border-bottom-color:#26262a;
    backdrop-filter:blur(8px)}
  .nav-in{max-width:1280px;margin:0 auto;padding:16px 28px;display:flex;
    align-items:center;gap:30px}
  .marca{display:flex;align-items:center;gap:12px;text-decoration:none}
  .marca img{height:34px;width:auto}
  .marca span{font-weight:600;font-size:13px;letter-spacing:.42em;color:#bdbdbd}
  .nav-links{display:flex;gap:26px;margin-left:auto}
  .nav-links a{font-size:12px;font-weight:600;letter-spacing:.16em;
    text-transform:uppercase;text-decoration:none;color:var(--t2);transition:.15s}
  .nav-links a:hover{color:#fff}
  .nav .btn{padding:11px 18px;font-size:11px}
  .menu-b{display:none;margin-left:auto;background:none;border:0;color:#fff;
    width:40px;height:40px;cursor:pointer}
  .menu-b svg{width:26px;height:26px}
  @media (max-width:980px){
    .nav-links{display:none;position:absolute;top:100%;left:0;right:0;
      flex-direction:column;gap:0;background:#0b0b0c;border-bottom:1px solid #26262a}
    .nav.aberta .nav-links{display:flex}
    .nav-links a{padding:18px 28px;border-top:1px solid #1c1c1e}
    .nav .btn{display:none}
    .menu-b{display:block}
  }

  /* ---------- capa ---------- */
  .capa{position:relative;min-height:100svh;display:flex;align-items:flex-end;
    overflow:hidden;background:#000}
  .slide{position:absolute;inset:0;opacity:0;transition:opacity 1.6s ease}
  .slide.on{opacity:1}
  .slide div{position:absolute;inset:-4%;background-size:cover;
    background-position:center;transform:scale(1);will-change:transform}
  .slide.on div{animation:zoom 9s ease-out forwards}
  @keyframes zoom{from{transform:scale(1)}to{transform:scale(1.08)}}
  .capa::after{content:"";position:absolute;inset:0;
    background:linear-gradient(to top,#000000f0 0%,#000000a6 38%,#00000059 70%,#000000a6 100%),
      linear-gradient(to right,#000000b3 0%,#00000000 65%)}
  .capa-in{position:relative;z-index:2;width:100%;padding-top:150px;padding-bottom:70px}
  .capa h1{font-size:clamp(40px,7vw,96px);font-weight:800;line-height:.98;
    letter-spacing:-.015em;text-transform:uppercase;margin:22px 0 26px;max-width:14ch}
  .capa h1 em{display:block;text-transform:none;font-style:italic;font-weight:700;
    letter-spacing:-.02em}
  .capa p{font-size:18px;line-height:1.65;color:#d9d9d6;max-width:54ch}
  .capa .acts{display:flex;flex-wrap:wrap;gap:14px;margin-top:34px}
  .numeros{display:grid;grid-template-columns:repeat(4,1fr);margin-top:70px;
    border-top:1px solid #ffffff2e}
  .numeros div{padding:24px 24px 0 0}
  .numeros b{display:block;font-size:clamp(28px,3.4vw,46px);font-weight:800;
    line-height:1;font-variant-numeric:tabular-nums}
  .numeros span{display:block;margin-top:10px;font-size:11px;font-weight:600;
    letter-spacing:.24em;text-transform:uppercase;color:var(--t2)}
  .pontos{position:absolute;z-index:3;right:28px;bottom:34px;display:flex;gap:8px}
  .ponto{width:28px;height:2px;background:#ffffff4d;border:0;cursor:pointer;padding:0}
  .ponto.on{background:#fff}
  @media (max-width:760px){
    .numeros{grid-template-columns:1fr 1fr}
    .capa-in{padding-top:110px;padding-bottom:56px}
    .numeros b{font-size:30px;white-space:nowrap}
    .numeros{margin-top:48px}
    .pontos{display:none}
  }

  /* ---------- faixa de destaques (rolando) ---------- */
  .faixa-d{padding:90px 0 100px}
  .trilho{overflow:hidden;margin-top:42px;
    mask-image:linear-gradient(to right,transparent,#000 6%,#000 94%,transparent)}
  .corre{display:flex;gap:18px;width:max-content;animation:corre 70s linear infinite}
  .trilho:hover .corre{animation-play-state:paused}
  @keyframes corre{to{transform:translateX(-50%)}}
  .ficha{width:300px;flex:none;padding:26px 26px 22px;text-align:left;
    border:1px solid #3a3b40;background:var(--luz-p);color:var(--t1);
    cursor:pointer;transition:border-color .2s;font:inherit}
  .ficha:nth-child(even){background:var(--luz-c)}
  .ficha:hover{border-color:#bdbdbd}
  .ficha .topo{display:flex;justify-content:space-between;align-items:center;
    font-size:10px;font-weight:600;letter-spacing:.28em;text-transform:uppercase;
    color:var(--t2)}
  .ficha .cred{font-size:40px;font-weight:700;line-height:1;margin:26px 0 6px;
    font-variant-numeric:tabular-nums}
  .ficha .cred small{font-size:18px;font-weight:600}
  .ficha .lbl{font-size:10px;letter-spacing:.24em;text-transform:uppercase;
    color:var(--t2);font-weight:600}
  .ficha dl{margin-top:20px;border-top:1px solid #ffffff1f}
  .ficha dl div{display:flex;justify-content:space-between;padding:11px 0;
    border-bottom:1px solid #ffffff1f;font-size:14px}
  .ficha dt{color:var(--t2);font-size:10.5px;letter-spacing:.2em;
    text-transform:uppercase;font-weight:600;align-self:center}
  .ficha dd{font-weight:600;font-variant-numeric:tabular-nums}
  .ficha .ver-f{margin-top:16px;font-size:11px;letter-spacing:.22em;
    text-transform:uppercase;font-weight:700}
  @media (prefers-reduced-motion:reduce){
    .corre{animation:none;flex-wrap:wrap;width:auto}
    .slide.on div{animation:none}
  }

  /* ---------- dois segmentos ---------- */
  .segs{display:grid;grid-template-columns:1fr 1fr;gap:0}
  .seg-t{position:relative;min-height:440px;display:flex;align-items:flex-end;
    padding:44px;overflow:hidden;cursor:pointer;text-decoration:none;
    border:0;color:#fff;text-align:left;font:inherit;background:#000}
  .seg-t .ft{position:absolute;inset:0;background-size:cover;
    background-position:center;transition:transform 1.2s ease;
    filter:brightness(.75)}
  .seg-t:hover .ft{transform:scale(1.06)}
  .seg-t::after{content:"";position:absolute;inset:0;
    background:linear-gradient(to top,#000000f2 0%,#000000a6 50%,#00000080 100%)}
  .seg-t>div:not(.ft){position:relative;z-index:2}
  .seg-t h3{font-size:clamp(34px,4vw,58px);font-weight:800;text-transform:uppercase;
    line-height:1;margin:14px 0 14px}
  .seg-t p{color:#d9d9d6;font-size:15px}
  .seg-t p b{color:#fff}
  .seg-t .seta{display:inline-block;margin-top:20px;font-size:11px;font-weight:700;
    letter-spacing:.24em;text-transform:uppercase;border-bottom:1.5px solid #fff;
    padding-bottom:4px}
  @media (max-width:760px){.segs{grid-template-columns:1fr}.seg-t{min-height:320px;padding:30px}}

  /* ---------- catálogo (herdado, no escuro) ---------- */
  #cartas{background:var(--g900);padding-top:96px}
  #cartas .cab-cat{padding-bottom:30px}
  .filtros{background:#0f0f10f5;border-top:1px solid var(--linha);
    border-bottom:1px solid var(--linha);top:66px;backdrop-filter:blur(6px)}
  .filtros-in,.conta-bar,main{max-width:1280px}
  .rot{font-family:var(--sans);font-weight:600;font-size:10px;letter-spacing:.24em;
    color:var(--t3)}
  .pill,.campo,input[type=search],select,.marca-f,.tag,.btn-filtros{
    background:transparent;border-color:#3d3d3d;color:var(--t2)}
  .pill:hover,.marca-f:hover{border-color:#8a8a8a;color:var(--t1)}
  .pill.on,.marca-f.on{background:var(--t1);border-color:var(--t1);color:#0b0b0c}
  .btn-filtros .n2{color:#0b0b0c}
  select{background:transparent url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 12'%3E%3Cpath d='M2.5 4.5 6 8l3.5-3.5' stroke='%23bdbdbd' stroke-width='1.4' fill='none'/%3E%3C/svg%3E") no-repeat right 13px center/12px}
  select option{background:#161616;color:#f3f2ee}
  .campo span{font-family:var(--sans)}
  .conta-bar b{font-family:var(--sans);font-weight:600;letter-spacing:.2em;
    text-transform:uppercase;font-size:11px;color:var(--t2)}
  .quadro{background:var(--g850);border-color:#2b2b2b}
  .cab{background:#121213;border-color:#2b2b2b}
  .cab span{font-family:var(--sans);font-weight:600;letter-spacing:.2em}
  .linha-c{border-color:#222225}
  .linha-c:hover{background:#1d1d1f}
  .seg-ic{background:#232326;color:var(--t2)}
  .seg-txt span,.parc-n,.d-cod,.sem em{font-family:var(--sans);font-weight:500;
    letter-spacing:.12em}
  .val.forte{font-weight:700}
  .escada{background:#2b2b2b;color:#d9d9d6}
  .ver{border-color:#3d3d3d;color:var(--t2)}
  .linha-c:hover .ver{border-color:var(--t1);color:var(--t1)}
  .zap,.cons .ic{background:var(--t1);color:#0b0b0c}
  .zap:hover{background:#fff}
  .cel-k,.lin .k,.regras h3,.reservar h3,.semelhantes h3{font-family:var(--sans);
    font-weight:600;letter-spacing:.2em}
  #mais{display:block;margin:26px auto 0;padding:16px 30px;border:1.5px solid var(--t1);
    background:transparent;color:var(--t1);font:inherit;font-weight:700;
    font-size:12px;letter-spacing:.18em;text-transform:uppercase;cursor:pointer}
  #mais:hover{background:var(--t1);color:#0b0b0c}
  #mais[hidden]{display:none}
  #vazio{background:var(--g850);border-color:#2b2b2b}
  dialog{background:#141416;border-color:#3d3d3d}
  dialog::backdrop{background:#000000c7}
  .d-top{background:#141416}
  .lin.destaque .v{font-size:28px;font-weight:700}
  .regras{background:#1c1c1e}
  .cons a{border-color:#3d3d3d}
  .cons a:hover{border-color:var(--t1);background:#1c1c1e}
  .sem{border-color:#3d3d3d}
  .modo,.acoes{display:none!important}
  main{padding-bottom:110px}

  /* ---------- como funciona ---------- */
  .passos-g{display:grid;grid-template-columns:1.05fr .95fr;gap:70px;align-items:center}
  .passos{counter-reset:p;margin-top:10px}
  .passo{display:grid;grid-template-columns:62px 1fr;gap:18px;padding:24px 0;
    border-top:1px solid #ffffff24}
  .passo:last-child{border-bottom:1px solid #ffffff24}
  .passo::before{counter-increment:p;content:"0" counter(p);font-size:30px;
    font-weight:800;background:var(--metal);-webkit-background-clip:text;
    background-clip:text;color:transparent;line-height:1}
  .passo h3{font-size:18px;font-weight:700;margin-bottom:6px}
  .passo p{color:var(--t2);font-size:15px;line-height:1.65}
  .foto-alta{aspect-ratio:4/5;background-size:cover;background-position:center;
    position:relative;overflow:hidden}
  .foto-alta::after{content:"";position:absolute;inset:0;background:var(--sombra-foto)}
  .foto-alta blockquote{position:absolute;z-index:2;left:30px;right:30px;bottom:30px;
    font-size:24px;line-height:1.3;font-weight:300;font-style:italic}
  .foto-alta blockquote b{font-weight:800;font-style:normal;text-transform:uppercase}
  @media (max-width:900px){.passos-g{grid-template-columns:1fr;gap:44px}
    .foto-alta{aspect-ratio:16/11}}

  /* ---------- institucional ---------- */
  .inst{display:grid;grid-template-columns:1fr 1fr;gap:70px;align-items:center}
  .inst .foto-alta{aspect-ratio:4/5;max-height:640px;width:100%}
  .foto-alta.real::after{background:linear-gradient(to top,#000000cc 0%,#00000033 40%,#00000000 70%)}
  .foto-alta .leg{position:absolute;z-index:2;left:24px;bottom:20px;font-size:10.5px;
    font-weight:600;letter-spacing:.26em;text-transform:uppercase;color:#d9d9d6}
  .valores{display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin-top:70px;
    border-top:1px solid #ffffff24}
  .valor{padding:30px 30px 0 0}
  .valor h3{font-size:15px;font-weight:700;text-transform:uppercase;
    letter-spacing:.14em;margin-bottom:10px}
  .valor p{color:var(--t2);font-size:15px;line-height:1.65}
  @media (max-width:900px){.inst{grid-template-columns:1fr;gap:40px}
    .valores{grid-template-columns:1fr}}

  /* ---------- equipe ---------- */
  .equipe{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,340px));
    gap:26px;margin-top:50px}
  .pessoa{background:#0f0f10;border:1px solid #3a3b40}
  .pessoa .ft{aspect-ratio:4/5;background:#1c1c1e center top/cover;position:relative;
    display:grid;place-items:center}
  .pessoa .ft::after{content:"";position:absolute;inset:0;
    background:linear-gradient(to top,#000000cc 0%,#00000000 45%)}
  .pessoa .ini{font-size:84px;font-weight:800;letter-spacing:-.02em}
  .pessoa .info{padding:22px 24px 24px}
  .pessoa h3{font-size:20px;font-weight:700}
  .pessoa .cargo{font-size:10.5px;font-weight:600;letter-spacing:.26em;
    text-transform:uppercase;color:var(--t2);margin-top:6px}
  .pessoa .btn{margin-top:20px;width:100%;justify-content:center;padding:14px}

  /* ---------- faq e chamada final ---------- */
  section.faq{max-width:none;padding:110px 0}
  section.faq h2{font-family:var(--sans)}
  details{background:transparent;border-color:#ffffff24;padding:0}
  details:first-of-type{border-top:1px solid #ffffff24}
  summary{font-size:17px;font-weight:600;padding:22px 0}
  summary::before{font-family:var(--sans);font-weight:300;color:var(--t2)}
  details p{color:var(--t2);font-size:15.5px;line-height:1.7;padding-bottom:22px}
  .final{position:relative;padding:130px 0;text-align:center;overflow:hidden}
  .final .ft{position:absolute;inset:0;background-size:cover;background-position:center}
  .final::after{content:"";position:absolute;inset:0;background:#000000b8}
  .final .wrap{position:relative;z-index:2}
  .final h2{font-size:clamp(34px,5vw,68px);font-weight:800;text-transform:uppercase;
    line-height:1.02;margin:18px auto 30px;max-width:16ch}
  .final h2 em{display:block;text-transform:none;font-style:italic;font-weight:700}
  .final .acts{display:flex;justify-content:center;flex-wrap:wrap;gap:14px}

  /* ---------- rodapé ---------- */
  footer.rod{background:#000;color:var(--t2);padding:70px 0 40px;font-size:14px}
  .rod-g{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:40px}
  .rod h4{font-size:10.5px;font-weight:600;letter-spacing:.28em;
    text-transform:uppercase;color:var(--t3);margin-bottom:14px}
  .rod a{text-decoration:none;display:block;margin-bottom:8px;color:var(--t1)}
  .rod a:hover{text-decoration:underline}
  .rod .fim{margin-top:50px;padding-top:24px;border-top:1px solid #1f1f22;
    font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:var(--t3);
    display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px}
  .rod .nota-l{margin-top:22px;font-size:12.5px;color:#8a8a8a;max-width:90ch;
    line-height:1.6;letter-spacing:0;text-transform:none}
  @media (max-width:900px){.rod-g{grid-template-columns:1fr 1fr}}
  @media (max-width:560px){.rod-g{grid-template-columns:1fr}
    section.s{padding:80px 0}.wrap{padding-left:20px;padding-right:20px}}

  /* ---------- entrada ao rolar ---------- */
  .rv{opacity:0;transform:translateY(28px);transition:opacity .9s ease,transform .9s ease}
  .rv.vis{opacity:1;transform:none}
  @media (prefers-reduced-motion:reduce){.rv{opacity:1;transform:none}}
"""

MENU_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.6"><path d="M3 7h18M3 12h18M3 17h18"/></svg>')

JS_EXTRA = r"""
(function () {
  const nav = document.querySelector('.nav');
  const sol = () => nav.classList.toggle('solida', scrollY > 40);
  addEventListener('scroll', sol, {passive: true}); sol();
  document.querySelector('.menu-b').onclick = () => nav.classList.toggle('aberta');
  nav.querySelectorAll('.nav-links a').forEach(a =>
    a.addEventListener('click', () => nav.classList.remove('aberta')));

  /* capa: fotos que trocam sozinhas */
  const slides = [...document.querySelectorAll('.slide')];
  const pontos = [...document.querySelectorAll('.ponto')];
  let atual = 0, timer;
  const ir = i => {
    slides[atual].classList.remove('on'); pontos[atual].classList.remove('on');
    atual = (i + slides.length) % slides.length;
    slides[atual].classList.add('on'); pontos[atual].classList.add('on');
  };
  const roda = () => { clearInterval(timer); timer = setInterval(() => ir(atual + 1), 7000); };
  pontos.forEach((p, i) => p.onclick = () => { ir(i); roda(); });
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) roda();

  /* números que contam quando aparecem */
  const fmt = (n, d) => n.toLocaleString('pt-BR',
    {minimumFractionDigits: d, maximumFractionDigits: d});
  const contar = el => {
    const alvo = +el.dataset.n, d = +(el.dataset.d || 0);
    const pre = el.dataset.pre || '', suf = el.dataset.suf || '';
    const t0 = performance.now(), dur = 1600;
    const passo = t => {
      const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      el.textContent = pre + fmt(alvo * e, d) + suf;
      if (k < 1) requestAnimationFrame(passo);
    };
    requestAnimationFrame(passo);
  };

  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    e.target.classList.add('vis');
    e.target.querySelectorAll('[data-n]').forEach(contar);
    io.unobserve(e.target);
  }), {threshold: .15});
  document.querySelectorAll('.rv').forEach(el => io.observe(el));

  /* destaques e segmentos abrem o catálogo */
  document.querySelectorAll('.ficha').forEach(f =>
    f.onclick = () => abrir(f.dataset.cod));
  document.querySelectorAll('[data-ir-seg]').forEach(b => b.onclick = () => {
    const p = document.querySelector('.pill[data-seg="' + b.dataset.irSeg + '"]');
    if (p) p.click();
    document.getElementById('cartas').scrollIntoView({behavior: 'smooth'});
  });
})();
"""


def brl0(n):
    return f"{n:,.0f}".replace(",", ".")


def zap_link(fone, texto=""):
    from urllib.parse import quote
    return f"https://wa.me/{fone}" + (f"?text={quote(texto)}" if texto else "")


def destaques(cartas, n=12):
    """As de menor entrada sobre o crédito, alternando imóvel e veículo, só
    com crédito acima de R$ 40 mil (as pequenas puxariam a vitrine para
    baixo) e sem parcela escalonada, que não cabe numa ficha curta."""
    boas = [c for c in cartas if c["credito"] >= 40000 and not c.get("composta")]
    por = {s: sorted([c for c in boas if c["seg"] == s], key=lambda c: c["peso"])
           for s in ("imovel", "veiculo")}
    saida = []
    for i in range(n):
        for s in ("imovel", "veiculo"):
            if i < len(por[s]) and len(saida) < n:
                saida.append(por[s][i])
    return saida


def ficha(c, rot):
    return (f'<button class="ficha" data-cod="{c["cod"]}">'
            f'<div class="topo"><span>{E(rot.get(c["seg"], ""))}</span>'
            f'<span>{E(c["adm"])}</span></div>'
            f'<div class="cred metal"><small>R$</small> {brl0(c["credito"])}</div>'
            f'<div class="lbl">Crédito liberado</div>'
            f'<dl><div><dt>Entrada</dt><dd>R$ {brl0(c["entradaFinal"])}</dd></div>'
            f'<div><dt>Parcelas</dt><dd>{c["parcelas"]}x R$ '
            f'{brl0(c["valorParcela"])}</dd></div></dl>'
            f'<div class="ver-f">Ver carta {c["cod"]} &rarr;</div></button>')


def pessoa(p, pasta_img):
    ini = "".join(w[0] for w in p["nome"].split()[:2]).upper()
    if p.get("foto"):
        ft = f'<div class="ft" style="background-image:url({p["foto"]})" role="img" aria-label="{E(p["nome"])}"></div>'
    else:
        ft = f'<div class="ft"><span class="ini metal">{E(ini)}</span></div>'
    primeiro = p["nome"].split()[0]
    return (f'<article class="pessoa rv">{ft}<div class="info">'
            f'<h3>{E(p["nome"])}</h3><div class="cargo">{E(p.get("cargo") or "Consultor")}</div>'
            f'<a class="btn vazio" href="{zap_link(p["fone"], "Olá, " + primeiro + "! Vim pelo site das cartas contempladas.")}" '
            f'target="_blank" rel="noopener">{{ZAP}} Falar com {E(primeiro)}</a>'
            f'</div></article>')


def montar(ctx):
    """ctx: cartas, equipe, cfg, logo, zap_svg, filtros_html, faq_html,
    js_catalogo, quando, rot."""
    cartas, cfg, equipe, rot = ctx["cartas"], ctx["cfg"], ctx["equipe"], ctx["rot"]
    zap = ctx["zap_svg"]
    im = [c for c in cartas if c["seg"] == "imovel"]
    ve = [c for c in cartas if c["seg"] == "veiculo"]
    total_cred = sum(c["credito"] for c in cartas)
    min_im = min((c["entradaFinal"] for c in im), default=0)
    min_ve = min((c["entradaFinal"] for c in ve), default=0)
    principal = equipe[0]
    msg_geral = "Olá! Vim pelo site e quero ajuda para escolher uma carta contemplada."
    insta = (cfg.get("instagram") or "").lstrip("@")

    if total_cred >= 1e9:
        n_cred = f'data-n="{total_cred / 1e9:.2f}" data-d="1" data-pre="R$ " data-suf=" bi"'
    else:
        n_cred = f'data-n="{round(total_cred / 1e6)}" data-pre="R$ " data-suf=" mi"'

    fichas = "".join(ficha(c, rot) for c in destaques(cartas))
    equipe_html = "".join(pessoa(p, "img/equipe") for p in equipe).replace("{ZAP}", zap)
    slides = [("img/hero-casa", "center 60%"), ("img/veiculos", "center"),
              ("img/chaves", "center 40%")]
    slides_html = "".join(
        f'<div class="slide{" on" if i == 0 else ""}"><div style="background-image:'
        f'url({s}.jpg);background-position:{pos}"></div></div>'
        for i, (s, pos) in enumerate(slides))
    pontos_html = "".join(
        f'<button class="ponto{" on" if i == 0 else ""}" aria-label="Foto {i + 1}"></button>'
        for i in range(len(slides)))

    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive">
<meta name="description" content="Cartas de consórcio contempladas disponíveis hoje — imóveis e veículos com crédito liberado. Vision, Passos/MG.">
<meta name="theme-color" content="#0b0b0c">
<title>Vision — Cartas de consórcio contempladas</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,300;0,400;0,500;0,600;0,700;0,800;1,300;1,700&display=swap">
<link rel="preload" as="image" href="img/hero-casa.jpg">
<style>{ctx["css_catalogo"]}{CSS}</style>
</head>
<body class="cliente">

<nav class="nav">
  <div class="nav-in">
    <a class="marca" href="#topo"><img src="{ctx["logo"]}" alt=""><span>VISION</span></a>
    <div class="nav-links">
      <a href="#cartas">Cartas</a><a href="#como">Como funciona</a>
      <a href="#sobre">A Vision</a><a href="#equipe">Equipe</a><a href="#duvidas">Dúvidas</a>
    </div>
    <a class="btn cheio" href="{zap_link(principal["fone"], msg_geral)}" target="_blank" rel="noopener">{zap} WhatsApp</a>
    <button class="menu-b" aria-label="Menu">{MENU_SVG}</button>
  </div>
</nav>

<header class="capa" id="topo">
  {slides_html}
  <div class="capa-in wrap">
    <div class="rotulo"><span class="fio"></span>Cartas de consórcio contempladas</div>
    <h1>Crédito liberado, <em class="metal">sem esperar sorteio.</em></h1>
    <p>Imóveis e veículos com a carta já contemplada. Você paga a entrada,
      segue com as parcelas e usa o crédito — com o custo total na tela antes
      de decidir.</p>
    <div class="acts">
      <a class="btn cheio" href="#cartas">Ver cartas disponíveis</a>
      <a class="btn vazio" href="{zap_link(principal["fone"], msg_geral)}" target="_blank" rel="noopener">{zap} Falar com um consultor</a>
    </div>
    <div class="numeros rv">
      <div><b data-n="{len(cartas)}">{len(cartas)}</b><span>Cartas hoje</span></div>
      <div><b {n_cred}>R$ {brl0(total_cred / 1e6)} mi</b><span>Em crédito</span></div>
      <div><b data-n="{len(im)}">{len(im)}</b><span>Imóveis</span></div>
      <div><b data-n="{len(ve)}">{len(ve)}</b><span>Veículos</span></div>
    </div>
  </div>
  <div class="pontos">{pontos_html}</div>
</header>

<section class="s cinza faixa-d">
  <div class="wrap rv">
    <div class="rotulo"><span class="fio"></span>Em destaque hoje</div>
    <h2 class="tit">Menor entrada <em>sobre o crédito.</em></h2>
  </div>
  <div class="trilho"><div class="corre">{fichas}{fichas}</div></div>
</section>

<section class="segs">
  <button class="seg-t" data-ir-seg="imovel">
    <div class="ft" style="background-image:url(img/imoveis.jpg)"></div>
    <div><div class="rotulo">{len(im)} cartas</div><h3>Imóveis</h3>
      <p>Casa, apartamento, terreno ou construção.<br>Entrada a partir de
      <b>R$ {brl0(min_im)}</b>.</p><span class="seta">Ver imóveis</span></div>
  </button>
  <button class="seg-t" data-ir-seg="veiculo">
    <div class="ft" style="background-image:url(img/veiculos.jpg)"></div>
    <div><div class="rotulo">{len(ve)} cartas</div><h3>Veículos</h3>
      <p>Carro, moto, caminhão ou utilitário.<br>Entrada a partir de
      <b>R$ {brl0(min_ve)}</b>.</p><span class="seta">Ver veículos</span></div>
  </button>
</section>

<section id="cartas">
  <div class="wrap cab-cat">
    <div class="rotulo"><span class="fio"></span>Catálogo atualizado em {E(ctx["quando"])}</div>
    <h2 class="tit">Todas as cartas <em>disponíveis.</em></h2>
    <p class="lead">Filtre pelo que você procura e abra a carta para ver
      entrada, parcelas, <b>custo total</b> e as regras de uso da administradora.</p>
  </div>
  {ctx["filtros_html"]}
</section>

<section class="s cinza" id="como">
  <div class="wrap passos-g">
    <div class="rv">
      <div class="rotulo"><span class="fio"></span>Como funciona</div>
      <h2 class="tit">Do primeiro contato <em>às chaves.</em></h2>
      <div class="passos">
        <div class="passo"><div><h3>Escolha a carta</h3><p>Filtre por valor de
          crédito, entrada e parcela. Cada carta mostra o custo total, sem letra miúda.</p></div></div>
        <div class="passo"><div><h3>Reserve com um consultor</h3><p>Chame no
          WhatsApp com o código da carta. Confirmamos a disponibilidade na hora.</p></div></div>
        <div class="passo"><div><h3>Transferência na administradora</h3><p>A
          administradora analisa o seu cadastro e transfere a cota para o seu nome.
          A Vision acompanha cada etapa.</p></div></div>
        <div class="passo"><div><h3>Use o crédito</h3><p>Com a cota no seu
          nome, o crédito vai para a compra do bem, dentro das regras da administradora.</p></div></div>
      </div>
    </div>
    <div class="foto-alta rv" style="background-image:url(img/chaves.jpg)">
      <blockquote>Crédito contemplado é <b>crédito pronto.</b> Sem fila, sem sorteio.</blockquote>
    </div>
  </div>
</section>

<section class="s preto" id="sobre">
  <div class="wrap">
    <div class="inst">
      <div class="foto-alta real rv" style="background-image:url(img/escritorio-equipe.jpg)"><span class="leg">Nosso escritório em Passos · MG</span></div>
      <div class="rv">
        <div class="rotulo"><span class="fio"></span>A Vision</div>
        <h2 class="tit">Crédito não é favor. <em>É estratégia.</em></h2>
        <p class="lead">A Vision é uma assessoria de crédito de
          <b>Passos, Minas Gerais</b>. Trabalhamos com crédito empresarial e
          com cartas de consórcio contempladas, ajudando cada cliente a
          encontrar a opção que cabe no bolso e no plano.</p>
        <p class="lead" style="margin-top:16px">Selecionamos as cartas,
          mostramos o custo real de cada uma e acompanhamos a transferência
          até o crédito estar liberado no seu nome.</p>
      </div>
    </div>
    <div class="valores">
      <div class="valor rv"><h3>Transparência</h3><p>Entrada, parcelas e custo
        total na tela. A taxa de transferência da administradora vem informada à parte.</p></div>
      <div class="valor rv"><h3>Atendimento próximo</h3><p>Você fala direto
        com um consultor, do primeiro contato até o crédito liberado.</p></div>
      <div class="valor rv"><h3>Análise de cada carta</h3><p>Conferimos as regras
        de uso da administradora antes de você fechar.</p></div>
    </div>
  </div>
</section>

<section class="s cinza" id="equipe">
  <div class="wrap">
    <div class="rv">
      <div class="rotulo"><span class="fio"></span>Equipe</div>
      <h2 class="tit">Quem vai <em>te atender.</em></h2>
    </div>
    <div class="equipe">{equipe_html}</div>
  </div>
</section>

<section class="s preto faq" id="duvidas">
  <div class="wrap">
    <div class="rv">
      <div class="rotulo"><span class="fio"></span>Dúvidas frequentes</div>
      <h2 class="tit">Antes de <em>decidir.</em></h2>
    </div>
    <div class="rv">{ctx["faq_html"]}</div>
  </div>
</section>

<section class="final">
  <div class="ft" style="background-image:url(img/hero-casa.jpg)"></div>
  <div class="wrap rv">
    <div class="rotulo">As cartas saem da lista ao longo do dia</div>
    <h2>Achou a sua? <em class="metal">Garanta antes que saia.</em></h2>
    <div class="acts">
      <a class="btn cheio" href="{zap_link(principal["fone"], msg_geral)}" target="_blank" rel="noopener">{zap} Chamar no WhatsApp</a>
      <a class="btn vazio" href="#cartas">Ver cartas</a>
    </div>
  </div>
</section>

<footer class="rod">
  <div class="wrap">
    <div class="rod-g">
      <div><a class="marca" href="#topo" style="margin-bottom:18px"><img src="{ctx["logo"]}" alt=""><span>VISION</span></a>
        <div>{E(cfg.get("endereco", ""))}</div><div style="margin-top:6px">CNPJ {E(cfg.get("cnpj", ""))}</div></div>
      <div><h4>Consultores</h4>{"".join(f'<a href="{zap_link(p["fone"])}" target="_blank" rel="noopener">{E(p["nome"])}</a>' for p in equipe)}</div>
      <div><h4>Atendimento</h4><div>{E(cfg.get("horario", ""))}</div></div>
      <div><h4>Redes</h4><a href="https://instagram.com/{E(insta)}" target="_blank" rel="noopener">Instagram @{E(insta)}</a></div>
    </div>
    <p class="nota-l">As cartas saem da lista ao longo do dia; a
      disponibilidade é confirmada no momento da reserva. O custo total é a
      soma da entrada com todas as parcelas restantes da cota. As
      administradoras aparecem identificadas pelo nome; a Vision não
      representa nenhuma delas. Fotos de imóveis e veículos ilustrativas.</p>
    <div class="fim"><span>Vision · Cartas contempladas</span><span>Passos · MG</span></div>
  </div>
</footer>

<script>{ctx["js_catalogo"]}</script>
<script>{JS_EXTRA}</script>
</body>
</html>'''
