#!/usr/bin/env python3
"""Gera os 10 sistemas reconstruídos a partir das fotos de referência.
Cada sistema é independente: pasta própria, CSS/JS próprios, dados transcritos da foto.
Sem dependências externas (funciona offline, abrindo index.html)."""
import json, os, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from traducao import traduzir, traduzir_obj, traduzir_html

ROOT = os.path.join(os.path.dirname(__file__), "..", "sistemas-reconstruidos")
ROOT = os.path.abspath(ROOT)

CSS = r"""
*{box-sizing:border-box;margin:0;padding:0}
:root{--accent:__ACCENT__;--accent2:__ACCENT2__;--ink:__INK__;--muted:__MUTED__;
--glass:__GLASS__;--glass2:__GLASS2__;--line:__LINE__;--good:#22c55e;--warn:#f59e0b;--bad:#ef4444}
body{font-family:"Segoe UI",Inter,system-ui,-apple-system,sans-serif;color:var(--ink);
background:__BG__;min-height:100vh;padding:22px}
body::before,body::after{content:"";position:fixed;border-radius:50%;filter:blur(70px);z-index:0;pointer-events:none}
body::before{width:520px;height:520px;background:__GLOW1__;top:-160px;right:-80px;opacity:.55}
body::after{width:460px;height:460px;background:__GLOW2__;bottom:-180px;left:12%;opacity:.45}
.app{position:relative;z-index:1;display:grid;grid-template-columns:272px 1fr;gap:20px;max-width:1460px;margin:0 auto;align-items:start}
.glass{background:var(--glass);backdrop-filter:blur(18px) saturate(150%);-webkit-backdrop-filter:blur(18px) saturate(150%);
border:1px solid var(--line);border-radius:20px;box-shadow:0 18px 44px rgba(10,15,40,.28),inset 0 1px 0 rgba(255,255,255,.35)}
.sidebar{padding:22px 16px;position:sticky;top:22px}
.brand{display:flex;gap:12px;align-items:center;padding:2px 8px 18px}
.logo{width:46px;height:46px;border-radius:13px;flex:none;display:grid;place-items:center;color:#fff;
background:linear-gradient(135deg,var(--accent),var(--accent2));box-shadow:0 8px 20px rgba(0,0,0,.25)}
.logo svg{width:25px;height:25px}
.brand h1{font-size:17px;line-height:1.25;letter-spacing:.1px}
.brand small{color:var(--muted);font-size:11px;letter-spacing:1.6px;text-transform:uppercase}
.profile{display:flex;gap:12px;align-items:center;background:var(--glass2);border:1px solid var(--line);
border-radius:16px;padding:13px 14px;margin-bottom:18px}
.avatar{width:46px;height:46px;border-radius:50%;flex:none;display:grid;place-items:center;color:#fff;font-weight:700;
background:linear-gradient(135deg,#334155,#0f172a);border:2px solid rgba(255,255,255,.6)}
.profile b{font-size:15px}.profile small{display:block;color:var(--muted);font-size:12px;margin-top:2px}
.dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--good);margin-left:5px}
.menu-label{font-size:11px;letter-spacing:3px;color:var(--muted);text-align:left;padding:4px 10px 10px}
nav{display:grid;gap:8px}
.nav-btn{display:flex;align-items:center;gap:12px;width:100%;text-align:left;cursor:pointer;
padding:13px 15px;border-radius:13px;border:1px solid var(--line);background:var(--glass2);
color:var(--ink);font-size:14.5px;font-weight:600;transition:.18s}
.nav-btn svg{width:19px;height:19px;flex:none;opacity:.85}
.nav-btn:hover{transform:translateX(3px)}
.nav-btn.active{background:linear-gradient(90deg,var(--accent),var(--accent2));color:#fff;border-color:transparent;
box-shadow:0 10px 24px rgba(0,0,0,.25)}
.side-foot{margin-top:18px;padding:13px 14px;border-radius:14px;background:var(--glass2);border:1px solid var(--line);
font-size:12.5px;color:var(--muted);line-height:1.55}
.side-foot b{color:var(--ink)}
.logout{margin-top:14px;background:none;border:none;color:var(--muted);cursor:pointer;font-size:14px;
display:flex;gap:10px;align-items:center;padding:6px 10px}
.logout:hover{color:var(--ink)}
main{display:grid;gap:18px;min-width:0}
.topbar{padding:20px 24px;display:flex;align-items:center;gap:16px;flex-wrap:wrap}
.topbar .titles{flex:1;min-width:240px}
.topbar h2{font-size:27px;letter-spacing:-.3px}
.topbar p{color:var(--muted);font-size:13.5px;margin-top:4px}
.search{display:flex;align-items:center;gap:9px;background:var(--glass2);border:1px solid var(--line);
border-radius:999px;padding:10px 16px;min-width:250px}
.search input{border:none;background:none;outline:none;color:var(--ink);font-size:14px;width:100%}
.search input::placeholder{color:var(--muted)}
.search svg{width:18px;height:18px;flex:none;opacity:.8}
.logout svg{width:18px;height:18px;flex:none}
.logout{white-space:nowrap}
.list-item .k-ico svg{width:19px;height:19px}
.icon-btn{position:relative;width:42px;height:42px;border-radius:13px;border:1px solid var(--line);
background:var(--glass2);color:var(--ink);cursor:pointer;display:grid;place-items:center}
.icon-btn svg{width:19px;height:19px}
.badge{position:absolute;top:-5px;right:-5px;background:var(--bad);color:#fff;font-size:10px;font-weight:700;
min-width:17px;height:17px;border-radius:999px;display:grid;place-items:center;padding:0 4px}
.btn{border:none;cursor:pointer;border-radius:13px;padding:12px 18px;font-weight:700;font-size:14px;
background:linear-gradient(90deg,var(--accent),var(--accent2));color:#fff;box-shadow:0 10px 22px rgba(0,0,0,.22)}
.btn.ghost{background:var(--glass2);color:var(--ink);border:1px solid var(--line);box-shadow:none}
.user-chip{display:flex;align-items:center;gap:10px;background:var(--glass2);border:1px solid var(--line);
border-radius:999px;padding:5px 16px 5px 6px}
.user-chip .avatar{width:36px;height:36px;font-size:13px}
.user-chip b{font-size:14px}.user-chip small{display:block;color:var(--muted);font-size:11px}
.kpis{display:grid;grid-template-columns:repeat(__KPICOLS__,1fr);gap:16px}
.kpi{padding:19px 20px}
.kpi .k-head{display:flex;align-items:center;gap:9px;color:var(--muted);font-size:13px;font-weight:600}
.kpi .k-ico{width:34px;height:34px;border-radius:10px;display:grid;place-items:center;color:#fff;
background:linear-gradient(135deg,var(--accent),var(--accent2))}
.kpi .k-ico svg{width:18px;height:18px}
.kpi .k-val{font-size:35px;font-weight:800;letter-spacing:-.5px;margin:9px 0 5px}
.kpi .k-sub{font-size:12.5px;color:var(--muted);line-height:1.5}
.up{color:var(--good);font-weight:700}.down{color:#f97316;font-weight:700}.warn-t{color:var(--warn);font-weight:700}
.pill{display:inline-block;padding:3px 10px;border-radius:999px;font-size:11px;font-weight:700}
.pill.green{background:rgba(34,197,94,.18);color:#16a34a}.pill.amber{background:rgba(245,158,11,.2);color:#b45309}
.pill.red{background:rgba(239,68,68,.16);color:#dc2626}.pill.blue{background:rgba(59,130,246,.18);color:#2563eb}
.pill.gray{background:rgba(100,116,139,.2);color:var(--muted)}.pill.teal{background:rgba(20,184,166,.18);color:#0d9488}
.grid2{display:grid;grid-template-columns:1.55fr 1fr;gap:16px}
.panel{padding:20px 22px}
.panel h3{font-size:17.5px}
.panel .sub{color:var(--muted);font-size:12.5px;margin:4px 0 14px}
.panel-head{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;flex-wrap:wrap}
.link{color:var(--accent);font-weight:700;font-size:13px;cursor:pointer;background:none;border:none}
table{width:100%;border-collapse:collapse;font-size:13.5px}
th{text-align:left;color:var(--muted);font-size:11px;letter-spacing:.8px;text-transform:uppercase;
padding:10px 10px;border-bottom:1px solid var(--line);cursor:pointer;white-space:nowrap}
td{padding:12px 10px;border-bottom:1px solid var(--line);vertical-align:middle}
tr:last-child td{border-bottom:none}
tbody tr:hover{background:rgba(127,150,255,.08)}
.cell-main{display:flex;gap:11px;align-items:center}
.cell-main .avatar{width:38px;height:38px;font-size:12px}
.cell-main small{display:block;color:var(--muted);font-size:12px;margin-top:1px}
.bar{height:6px;border-radius:99px;background:rgba(100,116,139,.28);overflow:hidden;min-width:90px;margin-top:5px}
.bar i{display:block;height:100%;border-radius:99px;background:linear-gradient(90deg,var(--accent),var(--accent2))}
.row-act{background:none;border:none;color:var(--muted);cursor:pointer;font-size:18px;padding:4px 8px}
.legend{display:grid;gap:10px;font-size:13px}
.legend div{display:flex;align-items:center;gap:9px}
.sw{width:11px;height:11px;border-radius:50%;flex:none}
.legend span{margin-left:auto;color:var(--muted)}
.donut-wrap{display:flex;gap:20px;align-items:center;flex-wrap:wrap}
.hbars{display:grid;gap:11px;font-size:13px}
.hbars .hb{display:grid;grid-template-columns:52px 1fr 42px;gap:10px;align-items:center}
.hbars .track{height:15px;border-radius:6px;background:rgba(100,116,139,.22);overflow:hidden}
.hbars .track i{display:block;height:100%;background:linear-gradient(90deg,var(--accent),var(--accent2));border-radius:6px}
.list{display:grid;gap:10px}
.list-item{display:flex;gap:13px;align-items:center;background:var(--glass2);border:1px solid var(--line);
border-radius:14px;padding:13px 15px;font-size:13.5px}
.list-item small{display:block;color:var(--muted);margin-top:2px;font-size:12px}
.list-item .end{margin-left:auto;text-align:right;font-weight:700;white-space:nowrap}
.file-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.file-card{background:var(--glass2);border:1px solid var(--line);border-radius:15px;padding:16px}
.file-card b{font-size:14px;display:block;margin:11px 0 4px;word-break:break-all}
.file-card small{color:var(--muted);font-size:12px;display:block;line-height:1.5}
.file-ico{width:44px;height:44px;border-radius:11px;display:grid;place-items:center;color:#fff;font-weight:800;font-size:11px}
.roadmap{display:grid;gap:14px;font-size:13.5px}
.rm-head,.rm-row{display:grid;grid-template-columns:170px 1fr 110px;gap:14px;align-items:center}
.rm-head{color:var(--muted);font-size:12px;text-align:center}
.rm-track{position:relative;height:16px;border-radius:99px;background:rgba(100,116,139,.2)}
.rm-track i{position:absolute;top:0;height:100%;border-radius:99px;background:linear-gradient(90deg,var(--accent),var(--accent2))}
.matrix{display:grid;grid-template-columns:repeat(5,1fr);gap:5px}
.matrix div{height:44px;border-radius:8px;display:grid;place-items:center;font-weight:800;color:#fff;font-size:14px}
.zones{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.zone{border:1.5px dashed var(--line);border-radius:14px;padding:16px;background:var(--glass2);font-size:13px}
.zone b{display:block;font-size:14px;margin-bottom:3px}
.zone small{color:var(--muted)}
.view{display:none}.view.on{display:grid;gap:18px}
.modal-bg{position:fixed;inset:0;background:rgba(8,12,30,.55);backdrop-filter:blur(5px);z-index:50;
display:none;place-items:center;padding:18px}
.modal-bg.on{display:grid}
.modal{width:min(460px,100%);padding:24px;border-radius:20px;background:__MODALBG__;color:__INK__;
border:1px solid var(--line);box-shadow:0 30px 70px rgba(0,0,0,.4)}
.modal h3{font-size:19px;margin-bottom:4px}.modal p{color:var(--muted);font-size:13px;margin-bottom:16px}
.field{margin-bottom:13px}.field label{display:block;font-size:12.5px;font-weight:700;margin-bottom:6px;color:var(--muted)}
.field input,.field select{width:100%;padding:12px 14px;border-radius:12px;border:1px solid var(--line);
background:var(--glass2);color:var(--ink);font-size:14px;outline:none}
.modal-actions{display:flex;gap:10px;justify-content:flex-end;margin-top:18px}
.toast{position:fixed;bottom:24px;left:50%;transform:translate(-50%,80px);z-index:60;background:#0f172a;color:#fff;
padding:14px 22px;border-radius:14px;font-size:14px;font-weight:600;box-shadow:0 18px 40px rgba(0,0,0,.4);
transition:.3s;opacity:0;max-width:92vw;text-align:center}
.toast.on{transform:translate(-50%,0);opacity:1}
.empty{padding:26px;text-align:center;color:var(--muted);font-size:14px}
svg.chart{width:100%;height:auto;display:block}
.axis{font-size:11px;fill:var(--muted)}

.kanban{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(190px,1fr);gap:14px;overflow-x:auto;padding-bottom:6px}
.kcol{background:rgba(100,116,139,.12);border:1px solid var(--line);border-radius:16px;padding:13px}
.kcol h4{font-size:14px;display:flex;justify-content:space-between;align-items:center;margin-bottom:11px}
.kcol h4 span{background:rgba(100,116,139,.3);border-radius:99px;padding:1px 9px;font-size:12px}
.kcard{background:var(--glass2);border:1px solid var(--line);border-radius:13px;padding:13px;margin-bottom:10px;font-size:13px}
.kcard b{display:block;font-size:13.5px;line-height:1.4;margin-bottom:7px}
.kcard small{color:var(--muted);display:block;line-height:1.55}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:5px;text-align:center;font-size:12.5px}
.cal b{color:var(--muted);font-size:11px;padding:4px 0}
.cal span{padding:6px 0;border-radius:9px}
.cal span.today{background:linear-gradient(135deg,var(--accent),var(--accent2));color:#fff;font-weight:800}
.cal span.dim{opacity:.35}
.vbars{display:flex;align-items:flex-end;gap:9px;height:130px;padding-top:8px}
.vbars div{flex:1;display:grid;gap:6px;justify-items:center;font-size:11px;color:var(--muted)}
.vbars i{display:block;width:100%;max-width:30px;border-radius:7px 7px 3px 3px;background:linear-gradient(180deg,var(--accent2),var(--accent))}
.editor input,.editor textarea{width:100%;padding:12px 14px;border-radius:12px;border:1px solid var(--line);
background:var(--glass2);color:var(--ink);font-size:14px;outline:none;font-family:inherit}
.editor textarea{min-height:118px;resize:vertical;line-height:1.6}
.toolbar{display:flex;gap:8px;flex-wrap:wrap;margin:11px 0}
.toolbar button{border:1px solid var(--line);background:var(--glass2);color:var(--ink);border-radius:9px;
padding:7px 13px;cursor:pointer;font-weight:700}

/* Passada de design 22/12/2026 — aproximar das fotos: fundo bokeh, vidro, tipografia */
body::before{width:640px;height:640px;opacity:.5}
body::after{width:560px;height:560px;opacity:.42}
.glass{backdrop-filter:blur(26px) saturate(185%);-webkit-backdrop-filter:blur(26px) saturate(185%);
border-radius:22px;border-width:1.5px;
box-shadow:0 24px 54px rgba(8,12,38,.34),inset 0 1.5px 0 rgba(255,255,255,.55),inset 0 -1px 0 rgba(255,255,255,.14)}
.sidebar{border-radius:26px;padding:24px 17px}
.brand h1{font-size:18.5px}
.nav-btn{padding:14.5px 16px;font-size:15px;border-radius:14px;backdrop-filter:blur(12px)}
.nav-btn.active{box-shadow:0 12px 28px rgba(37,99,235,.45),inset 0 1px 0 rgba(255,255,255,.5)}
.topbar{padding:23px 26px}
.topbar h2{font-size:33px;font-weight:800;letter-spacing:-.5px}
.topbar p{font-size:14px}
.kpi{padding:22px 22px}
.kpi .k-head{font-size:13.5px}
.kpi .k-val{font-size:43px;margin:11px 0 6px}
.panel{padding:22px 24px}
.panel h3{font-size:19.5px}
.panel .sub{font-size:13px}
table{font-size:14px}
td{padding:13.5px 10px}
.avatar{background:linear-gradient(135deg,var(--accent),var(--accent2))}
.kcard,.file-card{border-radius:15px;backdrop-filter:blur(10px)}
.btn{border-radius:14px;box-shadow:0 12px 26px rgba(37,99,235,.38),inset 0 1px 0 rgba(255,255,255,.45)}

/* Passada 2 screenshot-to-code: painel grande de vidro + ícones inline */
main{background:var(--glass);backdrop-filter:blur(26px) saturate(185%);-webkit-backdrop-filter:blur(26px) saturate(185%);
border:1.5px solid var(--line);border-radius:26px;padding:20px;
box-shadow:0 24px 54px rgba(8,12,38,.34),inset 0 1.5px 0 rgba(255,255,255,.55)}
main>.glass{box-shadow:0 10px 26px rgba(8,12,38,.18),inset 0 1px 0 rgba(255,255,255,.4)}
main>.topbar{background:transparent;border:none;box-shadow:none;backdrop-filter:none;padding:4px 6px 2px}
.kpi .k-ico{width:auto;height:auto;background:none;color:var(--accent);border-radius:0}
.kpi .k-ico svg{width:21px;height:21px}
.kpi .k-head{color:var(--ink);font-weight:700}
.nav-btn{background:var(--glass2);box-shadow:inset 0 1px 0 rgba(255,255,255,.35)}
.profile{box-shadow:inset 0 1px 0 rgba(255,255,255,.4)}

/* Refinamento glassmorphism: borda luminosa, reflexo especular, foco visível */
.glass,main{box-shadow:0 24px 54px rgba(8,12,38,.34),inset 0 1.5px 0 rgba(255,255,255,.65),inset 1px 0 0 rgba(255,255,255,.22),inset -1px 0 0 rgba(255,255,255,.12),inset 0 -1px 0 rgba(255,255,255,.16)}
.kpi,.panel,.kcard,.file-card,.nav-btn,.profile,.side-foot,.search,.icon-btn,.user-chip{
background-image:linear-gradient(135deg,rgba(255,255,255,.16),rgba(255,255,255,.02) 55%,rgba(255,255,255,.07))}
.nav-btn.active{background-image:linear-gradient(90deg,var(--accent),var(--accent2))}
button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible,a:focus-visible{
outline:2.5px solid var(--accent);outline-offset:2px}

/* Passada profunda frontend-design: proporções das fotos */
body{padding:14px}
.app{grid-template-columns:302px 1fr;gap:16px;max-width:1540px}
.glass{border-radius:16px}
main{border-radius:18px;padding:16px}
.sidebar{border-radius:18px;top:14px}
.kpi,.panel{border-radius:14px}
.nav-btn{border-radius:10px;padding:13px 15px}
.kpi .k-val{font-weight:800}
.topbar h2{font-size:30px}
@media(max-width:1020px){.app{grid-template-columns:1fr}}
@media(max-width:1020px){main{padding:14px}}
@media(max-width:1020px){.app{grid-template-columns:1fr}.sidebar{position:static}
nav{grid-template-columns:repeat(auto-fill,minmax(150px,1fr))}.kpis{grid-template-columns:repeat(2,1fr)}
.grid2{grid-template-columns:1fr}.file-grid{grid-template-columns:repeat(2,1fr)}}
@media(max-width:560px){body{padding:12px;overflow-x:hidden}.app>*{min-width:0}main{min-width:0}.glass,.panel{min-width:0}.topbar{flex-wrap:wrap}.search{flex:1 1 160px;min-width:0}.panel-head{flex-wrap:wrap}svg{max-width:100%}.kpis{grid-template-columns:1fr}.file-grid{grid-template-columns:1fr}
.rm-head,.rm-row{grid-template-columns:110px 1fr 84px}table{font-size:12.5px}}

/* Acessibilidade WCAG (ciclo noturno 23/12/2026 3h) */
.skip{position:absolute;left:14px;top:-60px;z-index:99;background:#0f172a;color:#fff;
padding:11px 18px;border-radius:12px;font-weight:700;text-decoration:none;transition:top .18s}
.skip:focus{top:14px}
.search:focus-within{outline:2.5px solid var(--accent);outline-offset:2px}
.th-btn{background:none;border:none;color:inherit;font:inherit;letter-spacing:inherit;
text-transform:inherit;cursor:pointer;padding:2px 0;text-align:left}
.row-act{min-width:34px;min-height:34px;border-radius:9px}
.row-act:hover{background:rgba(127,150,255,.16)}
.logout{min-height:34px}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}
.nav-btn:hover{transform:none}}

/* Responsivo (ciclo noturno 23/12/2026 5h): itens de grid com min-width
   automático forçavam a largura do conteúdo — 17 dos 18 sistemas tinham
   rolagem horizontal em alguma largura (600–1024px) e o 016 estourava
   até em 1280px (página com 1609px). Colunas 1fr viram minmax(0,1fr),
   filhos de grid podem encolher e busca/títulos não travam a topbar. */
@media(min-width:1021px){.app{grid-template-columns:302px minmax(0,1fr)}}
main{grid-template-columns:minmax(0,1fr)}
.app>*,main>*,.view>*,.grid2>*,.kpis>*,.file-grid>*,.kanban>*{min-width:0}
.view.on{grid-template-columns:minmax(0,1fr)}
.grid2{grid-template-columns:minmax(0,1.55fr) minmax(0,1fr)}
@media(max-width:1020px){.grid2{grid-template-columns:minmax(0,1fr)}}
.kpis{grid-template-columns:repeat(__KPICOLS__,minmax(0,1fr))}
@media(max-width:1020px){.kpis{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.kpis{grid-template-columns:minmax(0,1fr)}}
.file-grid{grid-template-columns:repeat(3,minmax(0,1fr))}
.file-grid.duas{grid-template-columns:repeat(2,minmax(0,1fr))}
@media(max-width:1020px){.file-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.file-grid,.file-grid.duas{grid-template-columns:minmax(0,1fr)}}
.topbar .titles{min-width:0}
.search{min-width:0}
.search input{min-width:0}
"""

JS = r"""
const CFG = __CFG__;
const $ = s => document.querySelector(s);
const $$ = s => [...document.querySelectorAll(s)];
const storeKey = "recon-" + CFG.slug;
const PAGE_SIZE = 8;
let page = 1, editIndex = -1, sortKey = null, sortDir = 1, currentModuleLabel = "";
let records = load();
// Segurança (ciclo 23/12/2026 4h): o localStorage é entrada não confiável
// (outra aba, extensão ou edição manual). Só entram objetos simples, só as
// chaves conhecidas e só valores texto — um array envenenado ([null,"x"])
// quebrava a renderização inteira e objeto em campo quebrava a validação.
function sanitizeRecords(list){
  if(!Array.isArray(list)) return null;
  const keys = CFG.columns.map(c=>c.key).concat(["_sub","_barSub"]);
  return list.filter(r=>r && typeof r==="object" && !Array.isArray(r)).map(r=>{
    const out = {};
    keys.forEach(k=>{ const v = r[k];
      out[k] = (v===null || v===undefined) ? "" : String(v).slice(0,2000); });
    return out; }); }
function load(){ try{ const raw = localStorage.getItem(storeKey);
  if(raw !== null){ const r = sanitizeRecords(JSON.parse(raw)); if(r) return r; } }catch(e){}
  return structuredClone(CFG.records); }
function save(){ try{ localStorage.setItem(storeKey, JSON.stringify(records)); return true; }
  catch(e){ toast("Não foi possível salvar neste navegador (armazenamento cheio ou bloqueado). Exporte um CSV para não perder os dados.");
    return false; } }
function toast(msg){ const t=$("#toast"); t.textContent=msg; t.classList.add("on");
  clearTimeout(t._h); t._h=setTimeout(()=>t.classList.remove("on"),3400); }
function esc(s){ return String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c])); }
function initials(name){ return String(name).split(/\s+/).filter(Boolean).slice(0,2).map(w=>w[0]).join("").toUpperCase() || "?"; }
function pillClass(v){ v=String(v).toLowerCase();
  if(/(ativo|pago|conclu|excelente|mitigado|no prazo|em estoque|entregue|publicado|ganhos|qualificad|100%)/.test(v)) return "green";
  if(/(licença|pendente|revisão|agendad|planejado|alto|crítico|estoque baixo|processando|contatad|proposta)/.test(v)) return "amber";
  if(/(expirado|atrasado|inativo|devolvido)/.test(v)) return "red";
  if(/(andamento|em rota|enviado|novos leads)/.test(v)) return "blue"; return "gray"; }
function statusCol(){ return CFG.columns.find(c=>c.pill); }
// Busca em PT-BR (ciclo 23/12/2026 6h): sem acento tem que achar com acento
// ("licenca" → "Licença" achava 0 nos 18) e só valores visíveis entram —
// JSON.stringify(r) fazia o nome interno da chave ("dept", "status") casar
// com todos os registros.
function norm(s){ return String(s??"").normalize("NFD")
  .replace(/[\u0300-\u036f]/g,"").toLowerCase(); }
function filtered(){
  const q = norm(($("#globalSearch")?.value || "").trim());
  const f = $("#statusFilter")?.value || "";
  const sc = statusCol();
  return records.filter(r => (!q || CFG.columns.some(c=>norm(r[c.key]).includes(q))
      || norm(r._sub).includes(q) || norm(r._barSub).includes(q))
    && (!f || !sc || String(r[sc.key]??"") === f)); }
// Ordenação com valor real (ciclo 6h): localeCompare numeric ordenava
// "R$ 9.800" depois de "R$ 28.900" e "-R$ 22.000" depois de "-R$ 5.500";
// data "12 de jan. de 2024" também não ordena como texto. Converte moeda
// PT-BR (milhares, decimal, "mil"/"mi"), percentual, número e data.
function sortValue(v){
  const t = String(v??"").trim(); if(!t) return null;
  const meses = {jan:1,fev:2,mar:3,abr:4,mai:5,jun:6,jul:7,ago:8,set:9,out:10,nov:11,dez:12};
  let m = t.match(/^(\d{1,2})\s+de\s+([a-z]{3})\.?\s+de\s+(\d{4})$/i);
  if(m && meses[norm(m[2])]) return +m[3]*10000 + meses[norm(m[2])]*100 + +m[1];
  m = t.match(/^(\d{1,2})\/(\d{1,2})\/(\d{4})$/);
  if(m) return +m[3]*10000 + +m[2]*100 + +m[1];
  if(/^[+-]?\s*(R\$|\$)?\s*[\d.,]+\s*(%|mil|mi)?$/i.test(t)){
    const mult = /\bmi\b/i.test(t) ? 1e6 : /\bmil\b/i.test(t) ? 1e3 : 1;
    const n = parseFloat(t.replace(/[^\d.,-]/g,"")
      .replace(/\.(?=\d{3}(\D|$))/g,"").replace(",","."));
    if(!isNaN(n)) return n * mult; }
  return null; }
function compareValues(a, b){
  const va = sortValue(a), vb = sortValue(b);
  if(va !== null && vb !== null) return va - vb;
  return norm(a).localeCompare(norm(b), "pt-BR", {numeric:true}); }
function renderTable(tbodySel, rows){
  const tb = $(tbodySel); if(!tb) return;
  if(!rows.length){ tb.innerHTML = `<tr><td colspan="9" class="empty">Nenhum registro encontrado.</td></tr>`; return; }
  tb.innerHTML = rows.map(r=>{
    const i = records.indexOf(r);
    return `<tr>${CFG.columns.map((c,ci)=>{
      const v = r[c.key] ?? "";
      if(ci===0) return `<td><div class="cell-main"><div class="avatar">${esc(initials(v))}</div>
        <div><b>${esc(v)}</b>${r._sub?`<small>${esc(r._sub)}</small>`:""}</div></div></td>`;
      if(c.pill) return `<td><span class="pill ${pillClass(v)}">${esc(v)}</span></td>`;
      if(c.bar) return `<td><b>${esc(v)}</b><div class="bar" aria-hidden="true"><i style="width:${Math.min(100,Math.max(0,parseFloat(v)||0))}%"></i></div>
        ${r._barSub?`<small style="color:var(--muted)">${esc(r._barSub)}</small>`:""}</td>`;
      return `<td>${esc(v)}</td>`;}).join("")}
      <td style="white-space:nowrap"><button class="row-act" title="Editar registro" aria-label="Editar ${esc(r[CFG.columns[0].key] ?? "registro")}" onclick="editRecord(${i})">✎</button>
      <button class="row-act" title="Excluir registro" aria-label="Excluir ${esc(r[CFG.columns[0].key] ?? "registro")}" onclick="delRecord(${i})">···</button></td></tr>`;
  }).join("");
}
function renderStats(){
  const el = $("#moduleStats"); if(!el) return;
  const sc = statusCol(); let txt = "Total salvo neste navegador: " + records.length + " registro(s).";
  if(sc){ const counts = Object.create(null);
    records.forEach(r=>{ const v=String(r[sc.key]??"—"); counts[v]=(counts[v]||0)+1; });
    txt += " Por " + sc.label.toLowerCase() + ": " +
      Object.entries(counts).map(([k,v])=>k+" ("+v+")").join(" · ") + "."; }
  el.textContent = txt; }
function renderAll(){
  const rows = filtered();
  renderTable("#mainRows", rows.slice(0, CFG.previewRows || 8));
  const pages = Math.max(1, Math.ceil(rows.length / PAGE_SIZE));
  if(page > pages) page = pages;
  renderTable("#moduleRows", rows.slice((page-1)*PAGE_SIZE, page*PAGE_SIZE));
  const c = $("#recCount"); if(c) c.textContent = rows.length + " registro(s)";
  const pi = $("#pageInfo"); if(pi) pi.textContent = "Página " + page + " de " + pages;
  const pv = $("#pagePrev"), nx = $("#pageNext");
  if(pv) pv.disabled = page <= 1; if(nx) nx.disabled = page >= pages;
  // Painel Configurações/Relatórios acompanha os dados (ciclo 6h: após
  // "Excluir todos"/restaurar ele seguia mostrando a contagem antiga).
  const ex = $("#moduleExtra");
  if(ex && currentModuleLabel && /configura|relat|an[aá]lis/i.test(currentModuleLabel)){
    const focado = ex.contains(document.activeElement)
      ? document.activeElement.textContent.trim() : null;
    ex.innerHTML = moduleExtraHTML(currentModuleLabel);
    if(focado){ const b = [...ex.querySelectorAll("button")]
      .find(x=>x.textContent.trim()===focado); if(b) b.focus(); } }
  renderStats(); }
function prevPage(){ if(page>1){ page--; renderAll(); } }
function nextPage(){ page++; renderAll(); }
function delRecord(i){ const name = records[i][CFG.columns[0].key];
  if(!confirm("Excluir \"" + name + "\"?")) return;
  records.splice(i,1); const saved = save(); renderAll();
  if(saved) toast("Registro excluído: " + name); }
let lastFocus = null;
function openModal(){ editIndex = -1; $("#addForm").reset();
  $("#modalTitle").textContent = CFG.addLabel || "Adicionar";
  lastFocus = document.activeElement;
  $("#modalBg").classList.add("on"); $("#f0").focus(); }
function editRecord(i){ editIndex = i;
  CFG.columns.forEach((c,ci)=>{ $("#f"+ci).value = records[i][c.key] ?? ""; });
  $("#modalTitle").textContent = "Editar " + CFG.entity;
  lastFocus = document.activeElement;
  $("#modalBg").classList.add("on"); $("#f0").focus(); }
function closeModal(){ const bg = $("#modalBg"); if(!bg.classList.contains("on")) return;
  bg.classList.remove("on"); $("#addForm").reset(); editIndex = -1;
  if(lastFocus && document.contains(lastFocus)) lastFocus.focus(); lastFocus = null; }
function validate(rec, known){
  const mainKey = CFG.columns[0].key;
  if(!rec[mainKey]) return "Preencha o primeiro campo (" + CFG.columns[0].label + ").";
  // known: conjunto de valores já existentes (importação em lote). Sem ele,
  // importar 5.000 linhas varria todos os registros por linha (O(n²),
  // ~1,7s medidos no desktop e vários segundos no celular).
  const dup = known ? known.has(String(rec[mainKey]).trim().toLowerCase())
    : records.some((r,i)=> i!==editIndex &&
    String(r[mainKey]).trim().toLowerCase() === rec[mainKey].toLowerCase());
  if(dup) return "Já existe um registro com esse valor: " + rec[mainKey];
  for(const c of CFG.columns){ const v = rec[c.key] || "";
    if(v.includes("@") && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v))
      return "E-mail inválido no campo " + c.label + ": " + v;
    if(c.bar && v){ const n = parseFloat(v);
      if(isNaN(n) || n < 0 || n > 100) return c.label + " deve estar entre 0 e 100."; } }
  return null; }
function submitAdd(ev){ ev.preventDefault();
  const rec = editIndex >= 0 ? {...records[editIndex]} : {};
  CFG.columns.forEach((c,i)=>{ rec[c.key] = $("#f"+i).value.trim(); });
  const err = validate(rec); if(err){ toast(err); return; }
  const editing = editIndex >= 0;
  if(editing) records[editIndex] = rec; else records.unshift(rec);
  if(save()) toast(CFG.entity + (editing ? " atualizado(a): " : " adicionado(a): ") + rec[CFG.columns[0].key]);
  page = 1; renderAll(); closeModal(); }
function csvCell(v){ let t = String(v ?? "");
  // Anti-injeção de fórmula: também com espaços antes do sinal e | %
  if(/^\s*[=+\-@|%]/.test(t)) t = "'" + t;
  return '"' + t.replace(/"/g,'""') + '"'; }
function exportCSV(){
  const head = CFG.columns.map(c=>csvCell(c.label)).join(";");
  const lines = records.map(r=>CFG.columns.map(c=>csvCell(r[c.key])).join(";"));
  const blob = new Blob(["\ufeff"+head+"\n"+lines.join("\n")],{type:"text/csv;charset=utf-8"});
  const a=document.createElement("a"); a.href=URL.createObjectURL(blob);
  a.download=CFG.slug+".csv"; a.click(); setTimeout(()=>URL.revokeObjectURL(a.href), 500);
  toast("CSV exportado com " + records.length + " registro(s)."); }
function parseCSV(text){
  const rows = []; let row = [], cell = "", quoted = false;
  text = text.replace(/^\ufeff/, "");
  // Separador detectado pelo cabeçalho: CSV PT-BR usa ";" e valores com
  // vírgula decimal (R$ 3.240,50) não podem quebrar em duas colunas.
  const head = text.split(/\r?\n/, 1)[0] || "";
  const delim = (head.split(";").length >= head.split(",").length && head.includes(";")) ? ";" : ",";
  for(let i=0;i<text.length;i++){ const ch = text[i];
    if(quoted){ if(ch==='"'){ if(text[i+1]==='"'){ cell+='"'; i++; } else quoted=false; } else cell+=ch; }
    else if(ch==='"') quoted = true;
    else if(ch===delim){ row.push(cell); cell=""; }
    else if(ch==="\n" || ch==="\r"){ if(ch==="\r" && text[i+1]==="\n") i++;
      row.push(cell); cell=""; if(row.some(c=>c.trim())) rows.push(row); row=[]; }
    else cell+=ch; }
  row.push(cell); if(row.some(c=>c.trim())) rows.push(row);
  return rows; }
function importCSV(input){
  const file = input.files && input.files[0]; if(!file) return;
  // Limites de segurança: arquivo gigante travava a aba e estourava o
  // armazenamento local sem aviso.
  if(file.size > 2000000){ toast("CSV muito grande (máximo 2 MB). Divida o arquivo e importe em partes.");
    input.value=""; return; }
  file.text().then(text=>{
    const rows = parseCSV(text);
    if(rows.length > 5001){ toast("CSV com registros demais (máximo 5.000 por importação). Divida o arquivo.");
      input.value=""; return; }
    if(rows.length < 2){ toast("CSV sem registros para importar."); input.value=""; return; }
    const header = rows[0].map(h=>h.trim().toLowerCase());
    const idx = CFG.columns.map(c=>header.indexOf(c.label.toLowerCase()));
    if(idx[0] < 0){ toast("CSV inválido: falta a coluna \"" + CFG.columns[0].label + "\"."); input.value=""; return; }
    let added = 0, skipped = 0;
    const mainKey = CFG.columns[0].key;
    const known = new Set(records.map(r=>String(r[mainKey] ?? "").trim().toLowerCase()));
    rows.slice(1).forEach(cols=>{
      const rec = {};
      // Remove o apóstrofo anti-fórmula que o próprio exportCSV adiciona
      // (ex.: '+R$ 1.200 volta a ser +R$ 1.200 na reimportação).
      CFG.columns.forEach((c,i)=>{ rec[c.key] = idx[i]>=0 ? (cols[idx[i]]||"").trim().slice(0,2000).replace(/^'(?=\s*[=+\-@|%])/, "") : ""; });
      const err = validate(rec, known);
      if(err){ skipped++; return; }
      known.add(String(rec[mainKey]).trim().toLowerCase());
      records.push(rec); added++; });
    const saved = save(); page = 1; renderAll(); input.value = "";
    if(saved) toast("Importação concluída: " + added + " adicionado(s), " + skipped + " ignorado(s).");
  }).catch(()=>toast("Não foi possível ler o arquivo CSV.")); }
function restoreSeed(){
  if(!confirm("Restaurar os registros originais da foto? As alterações locais serão apagadas.")) return;
  records = structuredClone(CFG.records); const saved = save(); page = 1; renderAll();
  if(saved) toast("Registros originais restaurados."); }
function wrapSelection(before, after){
  const ta = $("#cmsBody"); if(!ta) return;
  const a = ta.selectionStart, b = ta.selectionEnd;
  const sel = ta.value.slice(a,b) || "texto";
  ta.value = ta.value.slice(0,a) + before + sel + after + ta.value.slice(b);
  ta.focus(); ta.setSelectionRange(a+before.length, a+before.length+sel.length); }

function clearRecords(){ if(!confirm("Excluir TODOS os registros deste sistema?")) return;
  records = []; const saved = save(); page = 1; renderAll();
  if(saved) toast("Registros excluídos."); }
function moduleExtraHTML(label){
  const sc = statusCol(); let counts = "";
  if(sc){ const map = Object.create(null); records.forEach(r=>{ const v = r[sc.key]||"—"; map[v]=(map[v]||0)+1; });
    counts = Object.entries(map).map(([k,v])=>'<span class="pill blue">'+esc(k)+": "+v+"</span>").join(" "); }
  if(/configura/i.test(label)) return '<div class="glass panel" style="margin-bottom:14px"><h3>Configurações do sistema</h3>'
    + '<p class="sub">'+esc(CFG.name)+' · '+records.length+' registro(s) salvos neste navegador.</p>'
    + '<div style="display:flex;gap:9px;flex-wrap:wrap">'
    + '<button class="btn ghost" onclick="exportCSV()">Exportar CSV</button>'
    + '<button class="btn ghost" onclick="restoreSeed()">Restaurar dados da foto</button>'
    + '<button class="btn ghost" onclick="clearRecords()">Excluir todos os registros</button></div></div>';
  if(/relat|an[aá]lis/i.test(label)) return '<div class="glass panel" style="margin-bottom:14px"><h3>Resumo do relatório</h3>'
    + '<p class="sub">Total de registros: <b>'+records.length+'</b></p><p>'+counts+'</p>'
    + '<div style="margin-top:11px"><button class="btn" onclick="exportCSV()">Exportar relatório CSV</button></div></div>';
  return ""; }
function go(view, btn){
  const label = btn ? btn.textContent.trim() : "";
  currentModuleLabel = view === "dashboard" ? "" : label;
  $$(".view").forEach(v=>v.classList.toggle("on", v.id==="view-"+view));
  $$(".nav-btn").forEach(b=>{ b.classList.toggle("active", b===btn);
    if(b===btn) b.setAttribute("aria-current","page"); else b.removeAttribute("aria-current"); });
  if(label && view!=="dashboard"){ $("#moduleTitle").textContent=label;
    $("#moduleSub").textContent = CFG.name + " · módulo " + label;
    const ex = $("#moduleExtra"); if(ex) ex.innerHTML = moduleExtraHTML(label); }
  const suave = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  window.scrollTo({top:0,behavior: suave ? "smooth" : "auto"}); }
document.addEventListener("DOMContentLoaded", ()=>{
  const sc = statusCol(), sel = $("#statusFilter");
  if(sel && sc && sc.options){ sel.innerHTML = '<option value="">Todos: ' + esc(sc.label) + "</option>" +
    sc.options.map(o=>'<option value="'+esc(o)+'">'+esc(o)+"</option>").join("");
    sel.addEventListener("change", ()=>{ page = 1; renderAll(); }); }
  else if(sel){ sel.style.display = "none"; }
  renderAll();
  $("#globalSearch")?.addEventListener("input", ()=>{ page = 1; renderAll(); });
  $("#addForm")?.addEventListener("submit", submitAdd);
  $("#modalBg")?.addEventListener("click", e=>{ if(e.target.id==="modalBg") closeModal(); });
  document.addEventListener("keydown", e=>{
    if(e.key==="Escape") closeModal();
    // Foco preso no modal aberto (Tab circula entre os campos/botões dele)
    if(e.key==="Tab" && $("#modalBg").classList.contains("on")){
      const els = $$("#modalBg button, #modalBg input, #modalBg select, #modalBg textarea")
        .filter(el => !el.disabled && el.offsetParent !== null);
      if(!els.length) return;
      const first = els[0], last = els[els.length-1];
      if(e.shiftKey && document.activeElement===first){ e.preventDefault(); last.focus(); }
      else if(!e.shiftKey && document.activeElement===last){ e.preventDefault(); first.focus(); } } });
  $$("th[data-k]").forEach(th=>th.addEventListener("click", ()=>{
    const k = th.dataset.k;
    sortDir = (sortKey === k) ? -sortDir : 1; sortKey = k;
    $$("th[data-k]").forEach(t=>t.setAttribute("aria-sort",
      t.dataset.k===k ? (sortDir>0 ? "ascending" : "descending") : "none"));
    records.sort((a,b)=>{ const ea = !String(a[k]??"").trim(), eb = !String(b[k]??"").trim();
      if(ea !== eb) return ea ? 1 : -1; // vazio sempre por último
      return sortDir*compareValues(a[k], b[k]); });
    save(); renderAll();
    toast("Ordenado por " + th.textContent.trim() + (sortDir>0 ? " (crescente)" : " (decrescente)")); }));
});
"""

ICONS = {
 "grid":'<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
 "users":'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.4 3.4-5 6.5-5s5.7 1.6 6.5 5"/><circle cx="17.5" cy="9" r="2.8"/><path d="M16 15.2c2.6.2 4.6 1.7 5.3 4.8"/>',
 "clock":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
 "money":'<rect x="2.5" y="6" width="19" height="12" rx="2"/><circle cx="12" cy="12" r="3"/><path d="M6 9.5h.01M18 14.5h.01"/>',
 "chart":'<path d="M3 20h18"/><path d="M5 16l4.5-5 3.5 3L18 7"/><path d="M14.5 7H18v3.5"/>',
 "building":'<rect x="5" y="3" width="14" height="18" rx="1.5"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2"/>',
 "report":'<path d="M5 20V10M11 20V4M17 20v-8"/><path d="M3 20h18"/>',
 "gear":'<circle cx="12" cy="12" r="3.2"/><path d="M12 2.8v3M12 18.2v3M2.8 12h3M18.2 12h3M5.5 5.5l2.1 2.1M16.4 16.4l2.1 2.1M18.5 5.5l-2.1 2.1M7.6 16.4l-2.1 2.1"/>',
 "box":'<path d="M12 2.8 21 7.5v9L12 21.2 3 16.5v-9Z"/><path d="M3 7.5 12 12l9-4.5M12 12v9"/>',
 "puzzle":'<path d="M10 3.5a2.3 2.3 0 1 1 4.6 0H20v5.4a2.3 2.3 0 1 0 0 4.6v6h-5.4a2.3 2.3 0 1 1-4.6 0H4v-5.4a2.3 2.3 0 1 0 0-4.6V3.5Z"/>',
 "flag":'<path d="M5 21V4"/><path d="M5 4h12l-2.5 4L17 12H5"/>',
 "chat":'<path d="M21 12a8 8 0 0 1-8 8H4l2.2-2.8A8 8 0 1 1 21 12Z"/>',
 "wallet":'<rect x="3" y="6" width="18" height="13" rx="2.5"/><path d="M3 10h18M16.5 15h.01"/>',
 "doc":'<path d="M6 2.8h8L19 8v13.2H6Z"/><path d="M14 2.8V8h5M9 13h6M9 17h6"/>',
 "refresh":'<path d="M20 12a8 8 0 1 1-2.3-5.6"/><path d="M20 3.5V8h-4.5"/>',
 "pie":'<path d="M12 3v9h9"/><path d="M20.5 15A9 9 0 1 1 9 3.5"/>',
 "shield":'<path d="M12 2.8 20 6v6c0 5-3.4 8-8 9.2C7.4 20 4 17 4 12V6Z"/><path d="m8.8 12 2.2 2.2 4.2-4.4"/>',
 "card":'<rect x="2.5" y="5" width="19" height="14" rx="2.5"/><path d="M2.5 10h19"/>',
 "target":'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.4"/>',
 "layers":'<path d="m12 3 9 5-9 5-9-5Z"/><path d="m3 13 9 5 9-5"/>',
 "truck":'<path d="M2.5 6h12v11h-12Z"/><path d="M14.5 10h4l3 3.5V17h-7"/><circle cx="7" cy="18.5" r="1.8"/><circle cx="17.5" cy="18.5" r="1.8"/>',
 "pin":'<path d="M12 21s-7-5.6-7-11a7 7 0 1 1 14 0c0 5.4-7 11-7 11Z"/><circle cx="12" cy="10" r="2.8"/>',
 "wrench":'<path d="M14.5 6.5a4.5 4.5 0 0 1 5.9-4.2l-3 3 1 2.6 2.6 1a4.5 4.5 0 0 1-5.9 4.6L7 21.7a2 2 0 0 1-2.8-2.8l8.2-8.2a4.5 4.5 0 0 1 2.1-4.2Z"/>',
 "fuel":'<path d="M5 21V5a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v16"/><path d="M3.5 21h13M15 9l3.5 3.5V18a2 2 0 0 0 4 0v-6l-3-3.5"/>',
 "folder":'<path d="M3 7a2 2 0 0 1 2-2h4l2 2.5h8a2 2 0 0 1 2 2V17a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2Z"/>',
 "bell":'<path d="M6 16v-5a6 6 0 1 1 12 0v5l1.5 3h-15Z"/><path d="M10 21a2.2 2.2 0 0 0 4 0"/>',
 "search":'<circle cx="11" cy="11" r="7"/><path d="m20.5 20.5-4.8-4.8"/>',
 "alert":'<path d="M12 3.5 22 20H2Z"/><path d="M12 10v4.5M12 17.3h.01"/>',
 "book":'<path d="M4 4a2 2 0 0 1 2-2h14v18H6a2 2 0 0 0-2 2Z"/><path d="M4 18a2 2 0 0 1 2-2h14"/>',
 "cap":'<path d="m12 4 10 5-10 5L2 9Z"/><path d="M6 11.5V16c0 1.7 2.7 3 6 3s6-1.3 6-3v-4.5M22 9v5"/>',
 "award":'<circle cx="12" cy="9" r="5.5"/><path d="m8.8 13.5-2 7 5.2-2.8 5.2 2.8-2-7"/>',
 "logout":'<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><path d="m16 17 5-5-5-5M21 12H9"/>',
 "calendar":'<rect x="3" y="5" width="18" height="16" rx="2.5"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "check":'<circle cx="12" cy="12" r="9"/><path d="m8.2 12.4 2.6 2.6 5-5.4"/>',
 "inbox":'<path d="M3 13.5 5.5 4h13L21 13.5V19a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 19Z"/><path d="M3 13.5h6l1.2 2h3.6l1.2-2h6"/>',
 "outbox":'<path d="M12 16V4M7.5 8.5 12 4l4.5 4.5"/><path d="M4 15v4a1.5 1.5 0 0 0 1.5 1.5h13A1.5 1.5 0 0 0 20 19v-4"/>',
}
def icon(name):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS.get(name, ICONS["grid"])}</svg>')

def esc(s): return html.escape(str(s))

def line_chart(points, labels, color="#38bdf8", color2=None, points2=None, h=190):
    w, pad = 640, 34
    allp = points + (points2 or [])
    lo, hi = min(allp), max(allp)
    span = (hi - lo) or 1
    lo -= span * .15; hi += span * .15
    def xy(pts):
        return [(pad + i * (w - 2 * pad) / max(1, len(pts) - 1),
                 14 + (hi - v) / (hi - lo) * (h - 52)) for i, v in enumerate(pts)]
    def path(pts):
        c = xy(pts)
        return "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in c), c
    p1, c1 = path(points)
    area = p1 + f" L{c1[-1][0]:.0f},{h-30} L{c1[0][0]:.0f},{h-30} Z"
    grid = "".join(f'<line x1="{pad}" x2="{w-pad}" y1="{14+i*(h-52)/3:.0f}" y2="{14+i*(h-52)/3:.0f}" '
                   f'stroke="rgba(120,140,180,.25)" stroke-dasharray="3 5"/>' for i in range(4))
    dots = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="{color}"><title>{v}</title></circle>'
                   for (x, y), v in zip(c1, points))
    second = ""
    if points2:
        p2, c2 = path(points2)
        second = (f'<path d="{p2}" fill="none" stroke="{color2}" stroke-width="2.6" stroke-linecap="round"/>' +
                  "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3.6" fill="{color2}"><title>{v}</title></circle>'
                          for (x, y), v in zip(c2, points2)))
    labs = "".join(f'<text class="axis" x="{pad+i*(w-2*pad)/max(1,len(labels)-1):.0f}" y="{h-8}" '
                   f'text-anchor="middle">{esc(l)}</text>' for i, l in enumerate(labels))
    return (f'<svg class="chart" viewBox="0 0 {w} {h}" role="img" aria-label="Gráfico de linha">{grid}'
            f'<path d="{area}" fill="{color}" opacity=".16"/>'
            f'<path d="{p1}" fill="none" stroke="{color}" stroke-width="3" stroke-linecap="round"/>'
            f'{second}{dots}{labs}</svg>')

def donut(parts, center_top, center_sub):
    # parts: [(label, pct, color, note)]
    import math
    r, cx, cy, circ = 74, 95, 95, 2 * math.pi * 74
    off, segs = 0.0, ""
    for label, pct, color, note in parts:
        ln = circ * pct / 100
        segs += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-width="30" '
                 f'stroke-dasharray="{max(0,ln-3):.1f} {circ-ln+3:.1f}" stroke-dashoffset="{-off:.1f}" '
                 f'transform="rotate(-90 {cx} {cy})"><title>{esc(label)} {pct}%</title></circle>')
        off += ln
    legend = "".join(f'<div><i class="sw" style="background:{c}"></i>{esc(l)}<span>{esc(n)}</span></div>'
                     for l, p, c, n in parts)
    return (f'<div class="donut-wrap"><svg width="190" height="190" viewBox="0 0 190 190" role="img" aria-label="Gráfico de distribuição">{segs}'
            f'<text x="95" y="92" text-anchor="middle" font-size="21" font-weight="800" fill="currentColor">{esc(center_top)}</text>'
            f'<text x="95" y="112" text-anchor="middle" font-size="11" fill="currentColor" opacity=".65">{esc(center_sub)}</text></svg>'
            f'<div class="legend" style="flex:1;min-width:170px">{legend}</div></div>')

def hbars(rows):
    return '<div class="hbars">' + "".join(
        f'<div class="hb"><span>{esc(l)}</span><div class="track"><i style="width:{p}%"></i></div><b>{p}%</b></div>'
        for l, p in rows) + '</div>'

def list_items(items):
    out = []
    for it in items:
        pill = f'<span class="pill {it.get("pillcls","gray")}">{esc(it["pill"])}</span> ' if it.get("pill") else ""
        out.append(f'<div class="list-item"><div class="k-ico" style="width:38px;height:38px;border-radius:11px;'
                   f'display:grid;place-items:center;color:#fff;background:linear-gradient(135deg,var(--accent),var(--accent2))">'
                   f'{icon(it.get("icon","doc"))}</div><div>{pill}<b>{esc(it["title"])}</b>'
                   f'<small>{esc(it.get("sub",""))}</small></div>'
                   f'<div class="end" style="color:{it.get("endcolor","inherit")}">{esc(it.get("end",""))}</div></div>')
    return '<div class="list">' + "".join(out) + '</div>'


def kanban(cols):
    out = '<div class="kanban">'
    for title, count, cards in cols:
        out += f'<div class="kcol"><h4>{esc(title)}<span>{count}</span></h4>'
        for c in cards:
            pill = f'<span class="pill {c.get("pillcls","blue")}">{esc(c["pill"])}</span>' if c.get("pill") else ""
            bar = f'<div class="bar"><i style="width:{c["bar"]}%"></i></div>' if c.get("bar") else ""
            out += f'<div class="kcard"><b>{esc(c["title"])}</b>{pill}<small>{esc(c.get("sub",""))}</small>{bar}</div>'
        out += '</div>'
    return out + '</div>'

def calendar_oct2024(today=18):
    # outubro/2024 real: dia 1 = terça; foto traz números embaralhados (ver ANALISE)
    days = ["Sun","Mon","Tue","Wed","Thu","Fri","Sat"]
    cells = "".join(f"<b>{d}</b>" for d in days) + '<span class="dim">29</span><span class="dim">30</span>'
    for d in range(1, 32):
        cells += f'<span class="{"today" if d==today else ""}">{d}</span>'
    cells += '<span class="dim">1</span><span class="dim">2</span>'
    return f'<div class="cal">{cells}</div>'

def vbars(rows):
    mx = max(v for _, v in rows)
    return '<div class="vbars">' + "".join(
        f'<div><i style="height:{round(v/mx*96)}px" title="{v}"></i>{esc(l)}</div>' for l, v in rows) + '</div>'

THEMES = {
 "dark-purple": dict(accent="#0ea5e9", accent2="#2563eb", ink="#f4f6ff", muted="#aeb8d8",
   glass="rgba(44,50,86,.58)", glass2="rgba(120,130,190,.20)", line="rgba(190,200,255,.28)",
   bg="radial-gradient(1100px 700px at 85% -10%,#3b2d7a 0%,transparent 55%),radial-gradient(900px 650px at 0% 110%,#123a7a 0%,transparent 55%),linear-gradient(140deg,#0b0e2a,#171238 55%,#0a1230)",
   glow1="#6d28d9", glow2="#0369a1", modal="#1c2148"),
 "light-blue": dict(accent="#4f46e5", accent2="#7c3aed", ink="#17203a", muted="#5d6b8c",
   glass="rgba(240,246,255,.52)", glass2="rgba(255,255,255,.55)", line="rgba(255,255,255,.75)",
   bg="radial-gradient(1100px 700px at 90% -10%,#c7d2fe 0%,transparent 55%),radial-gradient(900px 650px at 0% 110%,#a5f3fc 0%,transparent 55%),linear-gradient(140deg,#dbeafe,#e0e7ff 55%,#cffafe)",
   glow1="#a5b4fc", glow2="#67e8f9", modal="#eef3ff"),
 "dark-teal": dict(accent="#06b6d4", accent2="#0891b2", ink="#eef7fa", muted="#9db8c4",
   glass="rgba(15,40,54,.62)", glass2="rgba(90,150,175,.16)", line="rgba(140,210,230,.26)",
   bg="radial-gradient(1100px 700px at 88% -10%,#0e4a5e 0%,transparent 55%),radial-gradient(900px 650px at 0% 110%,#123a4a 0%,transparent 55%),linear-gradient(140deg,#04121c,#07222f 55%,#03101a)",
   glow1="#0e7490", glow2="#155e75", modal="#0b2735"),
 "light": dict(accent="#2563eb", accent2="#38bdf8", ink="#16213c", muted="#5d6b8c",
   glass="rgba(243,247,255,.54)", glass2="rgba(255,255,255,.58)", line="rgba(255,255,255,.8)",
   bg="radial-gradient(1100px 700px at 90% -10%,#bfdbfe 0%,transparent 55%),radial-gradient(900px 650px at 0% 110%,#ddd6fe 0%,transparent 55%),linear-gradient(140deg,#e2e8f0,#dbeafe 55%,#e0e7ff)",
   glow1="#93c5fd", glow2="#c4b5fd", modal="#f2f6ff"),
 "light-violet": dict(accent="#2563eb", accent2="#4f46e5", ink="#182242", muted="#5d6b8c",
   glass="rgba(244,245,255,.55)", glass2="rgba(255,255,255,.6)", line="rgba(255,255,255,.85)",
   bg="radial-gradient(1100px 700px at 92% -10%,#c7d2fe 0%,transparent 55%),radial-gradient(900px 650px at 0% 112%,#fbcfe8 0%,transparent 52%),linear-gradient(140deg,#e0e7ff,#eef2ff 55%,#dbeafe)",
   glow1="#a5b4fc", glow2="#f9a8d4", modal="#f4f5ff"),
 "dark-risk": dict(accent="#0d9488", accent2="#0891b2", ink="#eaf6f4", muted="#93b3ae",
   glass="rgba(10,38,42,.64)", glass2="rgba(80,160,155,.14)", line="rgba(120,220,205,.24)",
   bg="radial-gradient(1100px 700px at 88% -10%,#0b3f3a 0%,transparent 55%),radial-gradient(900px 650px at 0% 110%,#0a2e3d 0%,transparent 55%),linear-gradient(140deg,#02141a,#052a2c 55%,#02101a)",
   glow1="#0f766e", glow2="#155e75", modal="#07282b"),
 "dark-warehouse": dict(accent="#0ea5e9", accent2="#2563eb", ink="#eef4ff", muted="#a4b4d6",
   glass="rgba(34,48,88,.6)", glass2="rgba(110,140,210,.18)", line="rgba(175,200,255,.28)",
   bg="radial-gradient(1100px 700px at 88% -10%,#1e3a8a 0%,transparent 55%),radial-gradient(900px 650px at 0% 110%,#172554 0%,transparent 55%),linear-gradient(140deg,#0a1128,#13204a 55%,#0a1430)",
   glow1="#2563eb", glow2="#0369a1", modal="#16224c"),
 "light-sky": dict(accent="#0284c7", accent2="#06b6d4", ink="#12263c", muted="#52708c",
   glass="rgba(240,249,255,.55)", glass2="rgba(255,255,255,.62)", line="rgba(255,255,255,.85)",
   bg="radial-gradient(1100px 700px at 90% -10%,#bae6fd 0%,transparent 55%),radial-gradient(900px 650px at 0% 112%,#ddd6fe 0%,transparent 52%),linear-gradient(140deg,#e0f2fe,#f0f9ff 55%,#e0e7ff)",
   glow1="#7dd3fc", glow2="#c4b5fd", modal="#f0f9ff"),
}

def build_html(s):
    t = THEMES[s["theme"]]
    menu_html = ""
    for m in s["menu"]:
        active = " active" if m["view"] == "dashboard" else ""
        atual = ' aria-current="page"' if m["view"] == "dashboard" else ""
        menu_html += (f'<button class="nav-btn{active}"{atual} onclick="go(\'{m["view"]}\',this)">'
                      f'{icon(m["icon"])}{esc(m["label"])}</button>')
    kpis = ""
    for k in s["kpis"]:
        pill = f'<span class="pill {k.get("pillcls","green")}" style="margin-left:auto">{esc(k["pill"])}</span>' if k.get("pill") else ""
        kpis += (f'<section class="glass kpi"><div class="k-head"><span class="k-ico">{icon(k["icon"])}</span>'
                 f'{esc(k["label"])}{pill}</div><div class="k-val">{esc(k["value"])}</div>'
                 f'<div class="k-sub">{k["sub"]}</div></section>')
    cols = s["columns"]
    ths = "".join(f'<th data-k="{c["key"]}" aria-sort="none"><button type="button" class="th-btn">{esc(c["label"])}</button></th>' for c in cols) + "<th>Action</th>"
    fields = ""
    for i, c in enumerate(cols):
        if c.get("options"):
            opts = "".join(f'<option>{esc(o)}</option>' for o in c["options"])
            fields += f'<div class="field"><label for="f{i}">{esc(c["label"])}</label><select id="f{i}">{opts}</select></div>'
        else:
            fields += (f'<div class="field"><label for="f{i}">{esc(c["label"])}</label>'
                       f'<input id="f{i}" maxlength="500" placeholder="{esc(c.get("ph",""))}"></div>')
    cfg = {"slug": s["slug"], "name": s["name"], "entity": s["entity"],
           "addLabel": s.get("addLabel","Adicionar"), "columns": cols, "records": s["records"], "previewRows": s.get("preview", 6),
           "menu": [{"view": m["view"], "label": m["label"]} for m in s["menu"]]}
    css = (CSS.replace("__ACCENT2__", t["accent2"]).replace("__ACCENT__", t["accent"])
           .replace("__INK__", t["ink"]).replace("__MUTED__", t["muted"])
           .replace("__GLASS2__", t["glass2"]).replace("__GLASS__", t["glass"])
           .replace("__LINE__", t["line"]).replace("__BG__", t["bg"])
           .replace("__GLOW1__", t["glow1"]).replace("__GLOW2__", t["glow2"])
           .replace("__MODALBG__", t["modal"]).replace("__KPICOLS__", str(len(s["kpis"]))))
    # Pills e setas: cor de texto legível no tema (antes fixa, ilegível no escuro)
    if s["theme"].startswith("dark"):
        css += ("\n.pill.green{color:#4ade80}.pill.amber{color:#fbbf24}.pill.red{color:#f87171}"
                ".pill.blue{color:#60a5fa}.pill.teal{color:#2dd4bf}"
                ".up{color:#4ade80}.down{color:#fb923c}.warn-t{color:#fbbf24}\n")
    else:
        css += ("\n.pill.green{color:#15803d}.pill.amber{color:#92400e}.pill.red{color:#b91c1c}"
                ".pill.blue{color:#1d4ed8}.pill.teal{color:#0f766e}"
                ".up{color:#15803d}.down{color:#c2410c}.warn-t{color:#b45309}\n")
    js = JS.replace("__CFG__", json.dumps(traduzir_obj(cfg), ensure_ascii=False))
    search_ph = s.get("search", "Search…")
    add_btn = f'<button class="btn" onclick="openModal()">+ {esc(s["addLabel"])}</button>' if s.get("addLabel") else ""
    notif = f'<span class="badge">{s["notif"]}</span>' if s.get("notif") else ""
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(s['name'])}</title>
<meta name="description" content="{esc(s['name'])} — sistema de gestão em Português do Brasil, com módulos, busca, cadastro, edição, exportação CSV e dados salvos no navegador.">
<meta name="theme-color" content="#0b0e2a">
<meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; object-src 'none'; base-uri 'none'; form-action 'self'">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Crect width='24' height='24' rx='6' fill='%232563eb'/%3E%3Cpath d='m12 5 7 3.5-7 3.5-7-3.5Z' fill='white'/%3E%3C/svg%3E">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<div class="app">
  <aside class="glass sidebar">
    <div class="brand"><div class="logo">{icon(s['logo'])}</div>
      <div><h1>{esc(s['name'])}</h1>{('<small>'+esc(s['brandSub'])+'</small>') if s.get('brandSub') else ''}</div></div>
    <div class="profile"><div class="avatar">S</div>
      <div><b>Spencer</b><small>Admin · Online<span class="dot"></span></small></div></div>
    <div class="menu-label">MENU</div>
    <nav aria-label="Menu principal">{menu_html}</nav>
    <div class="side-foot">{s['sideFoot']}</div>
    <button class="logout" onclick="toast('Sessão mantida — reconstrução local, sem servidor de login.')">{icon('logout')} Log out</button>
  </aside>
  <main id="conteudo" tabindex="-1">
    <header class="glass topbar">
      <div class="titles"><h2>{esc(s['title'])}</h2><p>{esc(s['subtitle'])}</p></div>
      {add_btn}
      <label class="search">{icon('search')}<input id="globalSearch" placeholder="{esc(search_ph)}" aria-label="{esc(search_ph)}"></label>
      <button class="icon-btn" title="Notifications" aria-label="Notifications" onclick="toast('{esc(s['notifText'])}')">{icon('bell')}{notif}</button>
      <button class="icon-btn" title="Settings" aria-label="Settings" onclick="toast('Configurações: dados salvos localmente neste navegador.')">{icon('gear')}</button>
      <div class="user-chip"><div class="avatar">S</div><div><b>Spencer</b><small>Admin · Online</small></div></div>
    </header>

    <div class="view on" id="view-dashboard">
      <div class="kpis">{kpis}</div>
      {s['middle']}
      <section class="glass panel">
        <div class="panel-head"><div><h3>{esc(s['tableTitle'])}</h3>
          <p class="sub">{esc(s['tableSub'])}</p></div>
          <div style="display:flex;gap:9px;flex-wrap:wrap">
            <button class="btn ghost" onclick="exportCSV()">Export CSV</button>
            <button class="btn" onclick="openModal()">+ {esc(s['addLabel'] or 'Add')}</button>
          </div></div>
        <div style="overflow-x:auto"><table><thead><tr>{ths}</tr></thead>
        <tbody id="mainRows"></tbody></table></div>
        <p class="sub">✎ edita · ··· exclui · clique num cabeçalho para ordenar. Filtro, importação e paginação completos ficam nos módulos do menu.</p>
      </section>
      {s.get('bottom','')}
    </div>

    <div class="view" id="view-module">
      <section class="glass panel">
        <div class="panel-head"><div><h3 id="moduleTitle">Module</h3>
          <p class="sub" id="moduleSub"></p></div>
          <div style="display:flex;gap:9px;flex-wrap:wrap;align-items:center">
            <span class="pill blue" id="recCount"></span>
            <select id="statusFilter" aria-label="Filtrar por status" style="padding:10px 12px;border-radius:12px;border:1px solid var(--line);background:var(--glass2);color:var(--ink)"></select>
            <button type="button" class="btn ghost" onclick="document.getElementById('importFile').click()">Importar CSV</button><input id="importFile" type="file" accept=".csv,text/csv" hidden onchange="importCSV(this)">
            <button class="btn ghost" onclick="exportCSV()">Export CSV</button>
            <button class="btn ghost" onclick="restoreSeed()">Restaurar dados da foto</button>
            <button class="btn" onclick="openModal()">+ {esc(s['addLabel'] or 'Add')}</button>
          </div></div>
        <div id="moduleExtra"></div>
        <p class="sub" id="moduleStats"></p>
        <p class="sub">Busca no topo e filtro acima filtram esta lista. Clique num cabeçalho para ordenar (clique de novo inverte). ✎ edita, ··· exclui. Alterações ficam salvas neste navegador e valem para todos os módulos.</p>
        <div style="overflow-x:auto"><table><thead><tr>{ths}</tr></thead>
        <tbody id="moduleRows"></tbody></table></div>
        <div style="display:flex;gap:10px;align-items:center;margin-top:13px">
          <button class="btn ghost" id="pagePrev" onclick="prevPage()">← Anterior</button>
          <span class="sub" id="pageInfo"></span>
          <button class="btn ghost" id="pageNext" onclick="nextPage()">Próxima →</button>
        </div>
      </section>
    </div>
  </main>
</div>

<div class="modal-bg" id="modalBg"><div class="modal" role="dialog" aria-modal="true" aria-labelledby="modalTitle">
  <h3 id="modalTitle">{esc(s['addLabel'] or 'Add')}</h3><p>{esc(s['name'])} — novo registro salvo localmente.</p>
  <form id="addForm">{fields}
    <div class="modal-actions"><button type="button" class="btn ghost" onclick="closeModal()">Cancel</button>
    <button type="submit" class="btn">Save</button></div>
  </form></div></div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script src="app.js"></script>
</body>
</html>
""", css, js

def M(*items):  # menu: (label, icon)
    return [{"label": l, "icon": i, "view": "dashboard" if n == 0 else "module"}
            for n, (l, i) in enumerate(items)]

def panel2(left_title, left_sub, left_body, right_title, right_sub, right_body):
    return (f'<div class="grid2"><section class="glass panel"><h3>{left_title}</h3>'
            f'<p class="sub">{left_sub}</p>{left_body}</section>'
            f'<section class="glass panel"><h3>{right_title}</h3>'
            f'<p class="sub">{right_sub}</p>{right_body}</section></div>')

SYSTEMS = []

SYSTEMS.append(dict(
 num=1, slug="sistema-001-employee-management", name="Employee Management System", logo="layers",
 theme="dark-purple", title="Overview", subtitle="Welcome back, Spencer · Today is October 9, 2024",
 search="Search employees…", addLabel="Add Employee", entity="Funcionário",
 notif="3", notifText="3 notificações: folha de pagamento e presença.",
 sideFoot="<b>142 employees</b><br>Payroll budget $84,200",
 menu=M(("Dashboard","grid"),("Employees","users"),("Attendance","clock"),("Payroll","money"),
        ("Performance","chart"),("Departments","building"),("Reports","report"),("Settings","gear")),
 kpis=[dict(icon="users",label="Total Employees",value="142",sub='<span class="up">+12 this month ↑ 9.2%</span>'),
       dict(icon="clock",label="Active Now",value="118",sub='<span class="up">92% on time</span><br><span class="up">+3% from yesterday ↑</span>'),
       dict(icon="calendar",label="Avg Attendance",value="92%",sub='<span class="down">-1.2% vs last week ↓</span>'),
       dict(icon="money",label="Payroll Budget",value="$84,200",sub='<span class="up">+5.4% this month ↑</span>')],
 middle=panel2("Monthly Attendance Trend","Last 6 months · Updated today · ● Attendance %",
   line_chart([86,90,91,94,98,100],["Jan","Feb","Mar","Apr","May","Jun"],"#38bdf8"),
   "Department Distribution","By headcount · 142 employees",
   donut([("Engineering",35,"#2563eb","35% · 50"),("Sales",25,"#06b6d4","25% · 36"),
          ("HR",15,"#7c3aed","15% · 21"),("Design",15,"#14b8a6","15% · 21"),
          ("Operations",10,"#8b5cf6","10% · 14")],"142","employees")),
 tableTitle="Recent Employees", tableSub="View all employees →", preview=4,
 columns=[dict(key="name",label="Employee",ph="Full name"),dict(key="dept",label="Department",
   options=["Engineering","Sales","HR","Design","Operations"]),
   dict(key="status",label="Status",pill=True,options=["Active","On Leave","Inactive"]),
   dict(key="perf",label="Performance",bar=True,ph="94%"),dict(key="join",label="Join Date",ph="Jan 12, 2024")],
 records=[dict(name="Alice Kim",_sub="alice.kim@company.com",dept="Engineering",status="Active",perf="94%",_barSub="Excellent",join="Jan 12, 2024"),
          dict(name="Marcus Lee",_sub="marcus.lee@company.com",dept="Sales",status="Active",perf="88%",_barSub="Good",join="Mar 3, 2024"),
          dict(name="Sofia Patel",_sub="sofia.patel@company.com",dept="HR",status="On Leave",perf="91%",_barSub="Good",join="Nov 20, 2023"),
          dict(name="James Wu",_sub="james.wu@company.com",dept="Design",status="Active",perf="96%",_barSub="Excellent",join="Feb 15, 2024")],
 foto="Foto 1 — dashboard escuro roxo/azul, sidebar à esquerda, 4 KPIs, linha de presença, donut de departamentos, tabela Recent Employees.",
 inferido="Ações dos módulos (Employees, Attendance, Payroll etc.) não aparecem na foto: implementadas como lista buscável/ordenável com cadastro local usando as mesmas colunas da tabela visível.",
))

# 2 Product Management Studio
roadmap_rows = [("Mobile App v3.0",0,68,"In Progress","blue"),("AI Insights Engine",22,96,"Planned","gray"),
                ("Payments Integration",48,96,"Planned","teal")]
roadmap = ('<div class="roadmap"><div class="rm-head"><span></span><span>Q4 2024 · Dec 2024 &nbsp;|&nbsp; '
           'Q1 2025 · Jan–Mar 2025 &nbsp;|&nbsp; Q2 2025 · Apr–Jun 2025 &nbsp;|&nbsp; Q3 2025 · Jul–Sep 2025</span><span></span></div>'
           + "".join(f'<div class="rm-row"><b>{n}</b><div class="rm-track"><i style="left:{a}%;width:{b-a}%"></i></div>'
                     f'<span class="pill {c}">{s}</span></div>' for n,a,b,s,c in roadmap_rows) + '</div>'
           '<h3 style="margin:20px 0 12px">Key Milestones</h3>'
           + list_items([dict(icon="check",title="Beta Release",sub="Jan 15, 2025 · On track",end="✓",endcolor="#16a34a"),
                         dict(icon="target",title="Public Launch",sub="Jun 01, 2025 · Planned",end="◎"),
                         dict(icon="target",title="Enterprise SSO",sub="Aug 20, 2025 · Planned",end="◎")]))
SYSTEMS.append(dict(
 num=2, slug="sistema-002-product-management-studio", name="Product Management Studio", logo="box",
 theme="light-blue", title="Product Roadmap",
 subtitle="Plan, track, and manage product development across initiatives · Q4 2024 → Q3 2025",
 search="Search products…", addLabel="New Product", entity="Produto",
 notif="1", notifText="1 notificação: milestone próximo.",
 sideFoot="<b>v2.4.1</b> · Help &amp; Support",
 menu=M(("Overview","grid"),("Products","box"),("Roadmap","layers"),("Features","puzzle"),
        ("Sprints","flag"),("Feedback","chat"),("Analytics","chart"),("Settings","gear")),
 kpis=[dict(icon="box",label="Total Products",value="24",sub='<span class="pill green">+2 this month</span>'),
       dict(icon="refresh",label="In Progress",value="6",sub='<span class="pill amber">◷ 3 due this month</span>'),
       dict(icon="check",label="Completed",value="6",sub='<span class="pill green">✓ 100% on target</span>')],
 middle=f'<section class="glass panel"><div class="panel-head"><div><h3>Roadmap Timeline</h3>'
        f'<p class="sub">Quarter View</p></div><button class="btn ghost" onclick="exportCSV()">↓ Export</button></div>{roadmap}</section>',
 tableTitle="Products", tableSub="Iniciativas do roadmap (Mobile App v3.0, AI Insights Engine, Payments Integration)",
 preview=6,
 columns=[dict(key="name",label="Product",ph="Product name"),dict(key="owner",label="Owner",ph="Owner"),
   dict(key="status",label="Status",pill=True,options=["In Progress","Planned","Completed"]),
   dict(key="progress",label="Progress",bar=True,ph="68%"),dict(key="due",label="Due",ph="Q2 2025")],
 records=[dict(name="Mobile App v3.0",_sub="Q4 2024 → Q2 2025",owner="Spencer",status="In Progress",progress="68%",due="Q2 2025"),
          dict(name="AI Insights Engine",_sub="Q1 2025 → Q3 2025",owner="Spencer",status="Planned",progress="22%",due="Q3 2025"),
          dict(name="Payments Integration",_sub="Q2 2025 → Q3 2025",owner="Spencer",status="Planned",progress="48%",due="Q3 2025"),
          dict(name="Beta Release",_sub="Milestone",owner="Spencer",status="Completed",progress="100%",_barSub="On track",due="Jan 15, 2025"),
          dict(name="Public Launch",_sub="Milestone",owner="Spencer",status="Planned",progress="0%",due="Jun 01, 2025"),
          dict(name="Enterprise SSO",_sub="Milestone",owner="Spencer",status="Planned",progress="0%",due="Aug 20, 2025")],
 foto="Foto 2 — tema claro azul/roxo, topbar com New Product, 3 KPIs, Roadmap Timeline Q4 2024→Q3 2025 com 3 barras, Key Milestones.",
 inferido="A foto não mostra tabela de produtos; a lista abaixo do roadmap usa só as iniciativas e milestones visíveis, com progresso estimado pelo comprimento das barras.",
))

# 3 Finance Suite
SYSTEMS.append(dict(
 num=3, slug="sistema-003-finance-suite", name="Finance Suite", brandSub="FINANCE SUITE", logo="layers",
 theme="dark-teal", title="Financial Management Center",
 subtitle="Welcome back, Spencer — here's your financial overview · October 2024",
 search="Search transactions, invoices…", addLabel="New Transaction", entity="Transação",
 notif="", notifText="Sem notificações novas.",
 sideFoot="<b>Spencer</b> · Admin · Online<br>Auto-refresh on · Export data",
 menu=M(("Overview","grid"),("Revenue","chart"),("Expenses","wallet"),("Invoices","doc"),
        ("Transactions","refresh"),("Budgets","pie"),("Reports","report"),("Settings","gear")),
 kpis=[dict(icon="chart",label="Total Revenue",value="$248,560",pill="↗ +12.4%",pillcls="green",sub="vs. last month $221,120"),
       dict(icon="wallet",label="Total Expenses",value="$132,340",pill="↘ -4.2%",pillcls="amber",sub="vs. last month $138,100"),
       dict(icon="money",label="Net Profit",value="$116,220",pill="+23.1%",pillcls="green",sub="Profit margin 46.8%"),
       dict(icon="doc",label="Outstanding Invoices",value="24",pill="+6 new",pillcls="amber",sub="$18,400 pending")],
 middle=panel2("Revenue vs Expenses","Last 6 Months · ● Revenue ● Expenses",
   line_chart([120,150,175,160,185,235],["May","Jun","Jul","Aug","Sep","Oct"],"#2dd4bf","#fb923c",[105,125,140,135,155,205]),
   "Recent Transactions","October 2024",
   list_items([dict(icon="building",title="Invoice #10284 · Acme Corp",sub="Oct 10 · Paid",end="-$3,240",endcolor="#f87171"),
               dict(icon="layers",title="Subscription · Cloud Hosting",sub="Oct 09 · Paid",end="+$1,200",endcolor="#4ade80"),
               dict(icon="doc",title="Invoice #10276 · Design Studio",sub="Oct 08 · Pending",end="-$5,500",endcolor="#f87171"),
               dict(icon="users",title="Payroll · Team Salaries",sub="Oct 07 · Paid",end="-$22,000",endcolor="#f87171")])),
 bottom='<section class="glass panel"><h3>Budget Allocation</h3><p class="sub">Last updated today at 09:42 AM · Auto-refresh on · Export data</p>'
   + donut([("Operations",35,"#38bdf8","35%"),("Marketing",25,"#a78bfa","25%"),
            ("Overhead",18,"#fbbf24","18%"),("R&D",22,"#2dd4bf","22%")],"$248k","revenue") + '</section>',
 tableTitle="Transactions", tableSub="Recent Transactions da foto, em tabela buscável", preview=6,
 columns=[dict(key="name",label="Transaction",ph="Invoice #…"),dict(key="cat",label="Category",
   options=["Invoice","Subscription","Payroll","Other"]),
   dict(key="status",label="Status",pill=True,options=["Paid","Pending"]),
   dict(key="amount",label="Amount",ph="-$3,240"),dict(key="date",label="Date",ph="Oct 10")],
 records=[dict(name="Invoice #10284 · Acme Corp",_sub="Oct 10",cat="Invoice",status="Paid",amount="-$3,240",date="Oct 10"),
          dict(name="Subscription · Cloud Hosting",_sub="Oct 09",cat="Subscription",status="Paid",amount="+$1,200",date="Oct 09"),
          dict(name="Invoice #10276 · Design Studio",_sub="Oct 08",cat="Invoice",status="Pending",amount="-$5,500",date="Oct 08"),
          dict(name="Payroll · Team Salaries",_sub="Oct 07",cat="Payroll",status="Paid",amount="-$22,000",date="Oct 07")],
 foto="Foto 3 — tema escuro teal, 4 KPIs financeiros, gráfico Revenue vs Expenses (May–Oct), Recent Transactions, Budget Allocation em pizza.",
 inferido="Valores mensais do gráfico estimados pela altura das linhas (a foto não traz eixo numérico legível). Percentuais do Budget Allocation transcritos da legenda; a soma visual da foto é inconsistente (35/25/18 + 22/18 duplicados) — usados 35/25/18/22.",
))

# 4 Vendor Management Portal
SYSTEMS.append(dict(
 num=4, slug="sistema-004-vendor-management-portal", name="Vendor Management Portal", brandSub="VMP · Vendor Management",
 logo="box", theme="light", title="Vendor Management Portal",
 subtitle="Dashboard · Vendors, contracts, invoices and compliance",
 search="Search vendors…", addLabel="Add Vendor", entity="Fornecedor",
 notif="", notifText="3 contratos vencendo em breve.",
 sideFoot="<b>v2.1.0</b> · Help &amp; Support",
 menu=M(("Dashboard","grid"),("Vendors","building"),("Contracts","doc"),("Invoices","doc"),
        ("Compliance","shield"),("Performance","chart"),("Payments","card"),("Settings","gear")),
 kpis=[dict(icon="building",label="Total Vendors",value="128",sub='<span class="up">+12 this month ↑</span>'),
       dict(icon="doc",label="Active Contracts",value="34",sub='<span class="warn-t">3 expiring soon ⚠</span>'),
       dict(icon="doc",label="Pending Invoices",value="19",sub="$42,380 due"),
       dict(icon="shield",label="Compliance Score",value="96%",sub='<span class="up">+2% from last quarter ↗</span>')],
 middle="",
 tableTitle="Vendors Overview", tableSub="All Categories · Export CSV · Showing 1–5 of 128 vendors", preview=5,
 columns=[dict(key="name",label="Vendor",ph="Vendor name"),dict(key="cat",label="Category",ph="Category"),
   dict(key="status",label="Status",pill=True,options=["Active","Pending Review","Inactive"]),
   dict(key="rating",label="Rating",ph="4.8 (132)"),dict(key="spend",label="Total Spend",ph="$24,500"),
   dict(key="renewal",label="Renewal",ph="Jan 22, 2026")],
 records=[dict(name="Acme Supplies Co.",_sub="AC",cat="Office & Facilities",status="Active",rating="4.8 (132) ★★★★★",spend="$24,500",renewal="—"),
          dict(name="GlobalTech Industries",_sub="GT · IT & Software",cat="IT & Software",status="Active",rating="4.5 (89)",spend="$31,200",renewal="Jan 22, 2026"),
          dict(name="SecureLogix",_sub="SE · Security Services",cat="Security Services",status="Pending Review",rating="4.2 (56)",spend="$9,800",renewal="Nov 30, 2025"),
          dict(name="Metro Packaging Ltd.",_sub="MP · Packaging & Logistics",cat="Packaging & Logistics",status="Active",rating="4.6 (104)",spend="$18,460",renewal="Feb 05, 2026"),
          dict(name="BrightNest Cleaning",_sub="BN · Maintenance",cat="Maintenance",status="Inactive",rating="3.9 (42)",spend="$4,120",renewal="Expired · Oct 10, 2025")],
 foto="Foto 4 — tema claro, topbar com Add Vendor/Filter, 4 KPIs, tabela Vendors Overview com 5 fornecedores, rating, spend e renewal.",
 inferido="Renewal da Acme Supplies Co. está cortado na foto (coluna mostra estrelas); registrado como '—'. Filtro por categoria implementado pela busca global.",
))

# 5 Campaign Management Suite
SYSTEMS.append(dict(
 num=5, slug="sistema-005-campaign-management-suite", name="Campaign Management Suite", logo="layers",
 theme="light-violet", title="Campaign Management Suite",
 subtitle="Monitor and manage your campaigns · Last updated Oct 9, 2026 at 09:42 AM",
 search="Search campaigns…", addLabel="Create Campaign", entity="Campanha",
 notif="3", notifText="3 notificações de campanha.",
 sideFoot="<b>v2.4.1</b> · Support",
 menu=M(("Dashboard","grid"),("Campaigns","target"),("Audiences","users"),("Creatives","layers"),
        ("Budget","wallet"),("Analytics","chart"),("Leads","users"),("Settings","gear")),
 kpis=[dict(icon="chart",label="Active Campaigns",value="12",sub='<span class="up">↑ +2 from last week · +18%</span>'),
       dict(icon="money",label="Total Spend",value="$24,380",sub='<span class="up">↑ +12.4% vs last month · +$2,680</span>'),
       dict(icon="target",label="CTR",value="3.2%",sub='<span class="up">↑ +0.4% vs last month · 1.2k clicks</span>'),
       dict(icon="check",label="Conversions",value="842",sub='<span class="up">↑ +8.1% vs last month · +63</span>')],
 middle=panel2("Campaign Performance","Impressions & Conversions · Past 30 days · ● Impressions · 148.2k ● Conversions · 842",
   line_chart([30,45,52,66,58,74,88,104],["Sep 10","Sep 15","Sep 20","Sep 25","Sep 30","Oct 5","Oct 9",""],"#2563eb","#10b981",[18,28,34,42,40,50,60,74]),
   "Audience Breakdown","By Age Group",
   hbars([("18–24",22),("25–34",41),("35–44",24),("45–54",9),("55+",4)])),
 tableTitle="Recent Campaigns", tableSub="Latest campaign activity", preview=6,
 columns=[dict(key="name",label="Campaign",ph="Campaign name"),dict(key="budget",label="Budget",ph="$10,000"),
   dict(key="spend",label="Spend",ph="$6,420"),dict(key="ctr",label="CTR",ph="3.8%"),
   dict(key="status",label="Status",pill=True,options=["Active","Scheduled","Paused"])],
 records=[dict(name="Summer Product Launch",_sub="●",budget="$10,000",spend="$6,420",ctr="3.8%",status="Active"),
          dict(name="Holiday Sale Prep",_sub="●",budget="$8,000",spend="$1,150",ctr="2.6%",status="Scheduled"),
          dict(name="Brand Awareness Q4",_sub="●",budget="$5,500",spend="$3,200",ctr="1.9%",status="Paused")],
 foto="Foto 5 — tema claro violeta, 4 KPIs (12 campanhas, $24,380, CTR 3.2%, 842 conversões), gráfico de performance, Audience Breakdown por idade, Recent Campaigns.",
 inferido="Pontos do gráfico estimados pela curva (sem eixo numérico legível).",
))

# 6 Fleet Management System
SYSTEMS.append(dict(
 num=6, slug="sistema-006-fleet-management-system", name="Fleet Management System", brandSub="FLEET", logo="pin",
 theme="light", title="Fleet Management System",
 subtitle="Search vehicles, drivers, routes… · System Online v2.4.1",
 search="Search vehicles, drivers, routes…", addLabel="Add Vehicle", entity="Veículo",
 notif="", notifText="Alertas: manutenção do Vehicle #204 em 2 dias.",
 sideFoot="<b>● System Online</b><br>v2.4.1",
 menu=M(("Dashboard","grid"),("Vehicles","truck"),("Drivers","users"),("Routes","pin"),
        ("Maintenance","wrench"),("Fuel","fuel"),("Analytics","chart"),("Settings","gear")),
 kpis=[dict(icon="truck",label="Active Vehicles",value="42",sub='<span class="up">+3 today</span>'),
       dict(icon="users",label="Active Drivers",value="28",sub='<span class="up">+1 today</span>'),
       dict(icon="pin",label="On Route",value="19",sub="5 scheduled"),
       dict(icon="fuel",label="Fuel Usage",value="1,240L",sub='<span class="up">-8% vs last week</span>')],
 middle=panel2("Vehicle Tracking Overview","Vehicles Active — Last 7 Days · Peak activity: Friday 14:30 — 38 vehicles",
   line_chart([18,24,20,28,24,36,42],["Mon","Tue","Wed","Thu","Fri","Sat","Sun"],"#2563eb"),
   "Fleet Status","75 / 75 Vehicles",
   donut([("Active",63,"#2563eb","47 vehicles"),("Idle",25,"#06b6d4","19 vehicles"),
          ("Maintenance",12,"#f59e0b","9 vehicles")],"75","vehicles")),
 bottom='<div class="grid2"><section class="glass panel"><h3>Recent Alerts</h3><p class="sub">Fleet alerts</p>'
   + list_items([dict(icon="alert",title="Vehicle #204 — Maintenance due in 2 days",sub="Maintenance",end="2h ago",endcolor="#d97706"),
                 dict(icon="alert",title="Driver John K — Route delayed (+15min)",sub="Route",end="4h ago",endcolor="#d97706"),
                 dict(icon="check",title="Vehicle #118 — Fuel refilled 180L",sub="Fuel",end="6h ago",endcolor="#d97706")])
   + '</section><section class="glass panel"><h3>Live Vehicle Map</h3>'
     '<p class="sub"><span class="up">●</span> 12 vehicles currently tracked — live</p>'
     '<div class="zones"><div class="zone"><b>📍 Vehicle #204</b><small>Maintenance due in 2 days</small></div>'
     '<div class="zone"><b>📍 Vehicle #118</b><small>Fuel refilled 180L</small></div>'
     '<div class="zone"><b>📍 On Route</b><small>19 vehicles · 5 scheduled</small></div>'
     '<div class="zone"><b>📍 Idle</b><small>19 vehicles</small></div></div></section></div>',
 tableTitle="Vehicles", tableSub="Veículos citados nos alertas e KPIs da foto", preview=6,
 columns=[dict(key="name",label="Vehicle",ph="Vehicle #…"),dict(key="driver",label="Driver",ph="Driver"),
   dict(key="status",label="Status",pill=True,options=["Active","Idle","Maintenance","On Route"]),
   dict(key="fuel",label="Fuel",ph="180L"),dict(key="note",label="Note",ph="Note")],
 records=[dict(name="Vehicle #204",_sub="Alert · 2h ago",driver="—",status="Maintenance",fuel="—",note="Maintenance due in 2 days"),
          dict(name="Vehicle #118",_sub="Alert · 6h ago",driver="—",status="Active",fuel="180L",note="Fuel refilled 180L"),
          dict(name="John K — Route",_sub="Alert · 4h ago",driver="John K",status="On Route",fuel="—",note="Route delayed (+15min)")],
 foto="Foto 6 — tema claro azul, busca de veículos/motoristas/rotas, 4 KPIs, tracking de 7 dias, donut Fleet Status 75 veículos, Recent Alerts, Live Vehicle Map.",
 inferido="Mapa ao vivo representado por zonas/pinos (sem serviço de mapas externo); percentuais do donut calculados de 47/19/9 sobre 75.",
))

# 7 Document Management Hub
files = [("Project Proposal.pdf","PDF · 4.2 MB · Modified 2h ago","Confidential","blue","#2563eb","PDF"),
         ("Q3 Report.docx","DOCX · 1.8 MB · Modified yesterday","Finance","green","#059669","DOC"),
         ("Design Mock.png","PNG · 3.1 MB · Modified 1 day ago","Design","red","#db2777","PNG"),
         ("Brand Assets.zip","ZIP · 12.4 MB · Modified 3 days ago","Assets","amber","#d97706","ZIP"),
         ("Invoice Oct.pdf","PDF · 850 KB · Modified 5 days ago","Finance","red","#dc2626","PDF"),
         ("Meeting Notes.md","MD · 24 KB · Modified 1 week ago","Notes","gray","#64748b","MD")]
file_grid = '<div class="file-grid">' + "".join(
  f'<div class="file-card"><div class="file-ico" style="background:{c}">{ext}</div>'
  f'<b>{esc(n)}</b><small>{esc(m)}</small><span class="pill {pc}" style="margin-top:8px">{esc(tag)}</span></div>'
  for n, m, tag, pc, c, ext in files) + '</div>'
SYSTEMS.append(dict(
 num=7, slug="sistema-007-document-management-hub", name="Document Management Hub", brandSub="v2.4 · Admin",
 logo="layers", theme="light-violet", title="Document Management Hub",
 subtitle="Manage, organize, and collaborate on documents · 124 total files · Updated just now",
 search="Search files, folders, tags…", addLabel="Upload", entity="Documento",
 notif="3", notifText="3 notificações: compartilhamentos e aprovações.",
 sideFoot="<b>Storage Usage</b><br>34.2 GB / 50 GB (68%)"
          '<div class="bar" style="margin-top:8px"><i style="width:68%"></i></div>',
 menu=M(("Dashboard","grid"),("Documents","doc"),("Folders","folder"),("Shared","users"),
        ("Recent","clock"),("Trash","doc"),("Workflows","layers"),("Settings","gear")),
 kpis=[dict(icon="doc",label="Total Documents",value="124",sub='<span class="up">↑ +12 this week</span>'),
       dict(icon="layers",label="Storage Used",value="34.2 GB",sub="68% used · 15.8 GB free"),
       dict(icon="users",label="Shared with Me",value="18",sub="4 new shares · 2 collaborators"),
       dict(icon="target",label="Active Workflows",value="5",sub="2 awaiting approval · 1 running")],
 middle=f'<section class="glass panel"><div class="panel-head"><div><h3>Recent Files</h3>'
        f'<p class="sub">Grid / List</p></div><button class="btn" onclick="openModal()">↑ Upload</button></div>{file_grid}</section>',
 tableTitle="Documents", tableSub="Recent Files da foto, em tabela buscável", preview=6,
 columns=[dict(key="name",label="Document",ph="file.pdf"),dict(key="type",label="Type",
   options=["PDF","DOCX","PNG","ZIP","MD","Other"]),
   dict(key="tag",label="Tag",pill=True,options=["Confidential","Finance","Design","Assets","Notes"]),
   dict(key="size",label="Size",ph="4.2 MB"),dict(key="modified",label="Modified",ph="2h ago")],
 records=[dict(name=n,_sub=m.split("·")[0].strip(),type=ext,tag=tag,size=m.split("·")[1].strip(),
               modified=m.split("Modified")[1].strip()) for n, m, tag, pc, c, ext in files],
 foto="Foto 7 — tema claro violeta, 4 KPIs (124 documentos, 34.2 GB, 18 compartilhados, 5 workflows), grade Recent Files com 6 arquivos, Storage Usage na sidebar.",
 inferido="Upload implementado como cadastro local do documento (nome/tipo/tag/tamanho); sem servidor de arquivos.",
))

# 8 Risk Management Center
matrix_colors = ["#2563eb","#f97316","#f97316","#ef4444","#dc2626",
                 "#2563eb","#facc15","#f97316","#f97316","#ef4444",
                 "#2563eb","#facc15","#facc15","#f97316","#ef4444",
                 "#1d4ed8","#facc15","#f97316","#ef4444","#b91c1c",
                 "#1e40af","#eab308","#f97316","#dc2626","#991b1b"]
matrix_vals = ["","","","","6","","","","8","","","","10","5","","","","","","","","","","","",""]
matrix = ('<div class="matrix">' + "".join(
  f'<div style="background:{c}">{v}</div>' for c, v in zip(matrix_colors, matrix_vals)) + '</div>'
  '<p class="sub" style="margin-top:10px">Severity → Priority &nbsp; '
  '<span class="pill blue">Low Risk</span> <span class="pill amber">Moderate</span> '
  '<span class="pill amber">High Risk</span> <span class="pill red">Critical</span></p>')
SYSTEMS.append(dict(
 num=8, slug="sistema-008-risk-management-center", name="Risk Management Center", brandSub="RISK MGMT",
 logo="shield", theme="dark-risk", title="Risk Management Center",
 subtitle="Monitor · Assess · Mitigate · Report",
 search="Search risks…", addLabel="Add Risk", entity="Risco",
 notif="3", notifText="3 alertas críticos, 5 avisos.",
 sideFoot="<b>SP</b> · Help &amp; Support",
 menu=M(("Dashboard","grid"),("Risks","shield"),("Incidents","alert"),("Assessments","doc"),
        ("Controls","check"),("Analytics","chart"),("Reports","report"),("Settings","gear")),
 kpis=[dict(icon="shield",label="Total Risks",value="48",sub='<span class="down">+3 this week ↗</span>'),
       dict(icon="flag",label="High Risk",value="6",sub='<span class="up">-1 from last week ↗</span>'),
       dict(icon="shield",label="Mitigated",value="32",sub='<span class="up">+8 this month</span>'),
       dict(icon="folder",label="Open",value="10",sub='<span class="warn-t">2 overdue</span>')],
 middle=panel2("Risk Matrix","Severity × Priority", matrix,
   "Risk Trend (Last 30 Days)","Peak: 18 on Oct 12 · Down 22% · Week 1 — Week 4",
   line_chart([8,10,9,13,12,15,14,17],["Week 1","","Week 2","","Week 3","","Week 4",""],"#2dd4bf")),
 bottom='<section class="glass panel"><h3>Risks by Category</h3><p class="sub">Cybersecurity 14 · Operational 11 · Compliance 9 · Financial 7 · Reputational 5</p>'
   + hbars([("Cyber",29),("Oper.",23),("Compl.",19),("Financ.",15),("Reput.",10)]) + '</section>',
 tableTitle="Recent Risk Activity", tableSub="Critical / High / Mitigated da foto", preview=6,
 columns=[dict(key="name",label="Risk",ph="Risk description"),dict(key="level",label="Level",pill=True,
   options=["Critical","High","Mitigated","Medium","Low"]),
   dict(key="owner",label="Assigned to",ph="IT Security"),dict(key="when",label="When",ph="Today, 09:42"),
   dict(key="priority",label="Priority",pill=True,options=["High","Medium","Low"])],
 records=[dict(name="Data breach risk - Cloud storage exposed",_sub="Today, 09:42",level="Critical",owner="IT Security",when="Today, 09:42",priority="High"),
          dict(name="Vendor compliance lapsed - Contract #2847",_sub="Yesterday, 16:20",level="High",owner="Compliance",when="Yesterday, 16:20",priority="Medium"),
          dict(name="Phishing attempt blocked - Email filter updated",_sub="Oct 14, 14:05 · Resolved",level="Mitigated",owner="IT Security",when="Oct 14, 14:05",priority="Low")],
 foto="Foto 8 — tema escuro teal/preto, 4 KPIs (48 riscos, 6 high, 32 mitigated, 10 open), Risk Matrix 5×5 colorida, Risk Trend 30 dias, Risks by Category, Recent Risk Activity.",
 inferido="Números dentro da matriz parcialmente legíveis (6, 8, 10, 5 posicionados como na foto); curva do trend estimada.",
))

# 9 Warehouse Management Control
stock = [("Pallet A-12 · Electronics",85,"85% · 1,240 units"),("Pallet B-07 · Apparel",62,"62% · 890 units"),
         ("Pallet C-03 · Perishables",22,"22% · 1,20 units · Low"),("Pallet D-11 · Raw Materials",71,"71% · 532 units")]
stock_html = '<div class="list">' + "".join(
  f'<div class="list-item"><div style="flex:1"><b>{esc(n)}</b><small>{esc(m)}</small>'
  f'<div class="bar"><i style="width:{p}%"></i></div></div><div class="end">{p}%</div></div>'
  for n, p, m in stock) + '</div><p class="sub" style="margin-top:12px">Updated 2 minutes ago · 4 warehouses</p>'
SYSTEMS.append(dict(
 num=9, slug="sistema-009-warehouse-management-control", name="Warehouse Management Control", logo="box",
 theme="dark-warehouse", title="Warehouse Management Control",
 subtitle="Administrator · Spencer",
 search="Search inventory…", addLabel="Add Item", entity="Item",
 notif="3", notifText="12 alertas de estoque baixo.",
 sideFoot="<b>4 warehouses</b><br>Updated 2 minutes ago",
 menu=M(("Dashboard","grid"),("Inventory","box"),("Inbound","inbox"),("Outbound","outbox"),
        ("Locations","pin"),("Picking","check"),("Analytics","chart"),("Settings","gear")),
 kpis=[dict(icon="box",label="Total Inventory",value="12,450",sub='<span class="up">+3.2% vs last week ↗</span>'),
       dict(icon="alert",label="Low Stock Alerts",value="12",sub='<span class="warn-t">Requires attention ⚠</span>'),
       dict(icon="refresh",label="Today's Movement",value="42",sub="24 Inbound · 18 Outbound")],
 middle=panel2("Stock Levels","See all", stock_html,
   "Warehouse Map View","Zoom + · Zoom − · Layers · ● In Stock ● Low Stock ● Outbound Ready",
   '<div class="zones"><div class="zone"><b>Zone A</b><small>A-01 to A-08</small></div>'
   '<div class="zone"><b>Zone B</b><small>B-01 to B-08</small></div>'
   '<div class="zone"><b>📍 Receiving</b><small>Inbound</small></div>'
   '<div class="zone"><b>📍 Shipping</b><small>Outbound Ready</small></div>'
   '<div class="zone"><b>🚚 Loading Dock</b><small>24 Inbound · 18 Outbound</small></div>'
   '<div class="zone"><b>⚠ Low Stock</b><small>12 alerts · Pallet C-03 at 22%</small></div></div>'),
 tableTitle="Inventory", tableSub="Pallets do Stock Levels da foto", preview=6,
 columns=[dict(key="name",label="Item / Pallet",ph="Pallet A-12"),dict(key="cat",label="Category",
   options=["Electronics","Apparel","Perishables","Raw Materials","Other"]),
   dict(key="level",label="Stock Level",bar=True,ph="85%"),dict(key="units",label="Units",ph="1,240 units"),
   dict(key="status",label="Status",pill=True,options=["In Stock","Low Stock","Outbound Ready"])],
 records=[dict(name="Pallet A-12",_sub="Electronics",cat="Electronics",level="85%",units="1,240 units",status="In Stock"),
          dict(name="Pallet B-07",_sub="Apparel",cat="Apparel",level="62%",units="890 units",status="In Stock"),
          dict(name="Pallet C-03",_sub="Perishables · Low",cat="Perishables",level="22%",units="1,20 units",status="Low Stock"),
          dict(name="Pallet D-11",_sub="Raw Materials",cat="Raw Materials",level="71%",units="532 units",status="In Stock")],
 foto="Foto 9 — tema escuro azul, 3 KPIs (12,450 inventário, 12 low stock, 42 movimentações), Stock Levels com 4 pallets, Warehouse Map View com Zone A/B, Receiving, Shipping, Loading Dock.",
 inferido="'1,20 units' do Pallet C-03 transcrito como aparece (provável corte de '1,200' na foto). Mapa representado por zonas.",
))

# 10 Learning Management System
courses = [("Python Basics",82,"245 students · Intermediate"),("Data Science Fundamentals",65,"180 students · Advanced"),
           ("UI/UX Design Workshop",90,"132 students · Beginner")]
courses_html = '<div class="list">' + "".join(
  f'<div class="list-item"><div style="flex:1"><b>{esc(n)}</b><small>{esc(m)}</small>'
  f'<div class="bar"><i style="width:{p}%"></i></div></div><div class="end">{p}%</div></div>'
  for n, p, m in courses) + '</div>'
SYSTEMS.append(dict(
 num=10, slug="sistema-010-learning-management-system", name="Learning Management System", brandSub="LMS",
 logo="cap", theme="light-sky", title="Welcome back, Spencer!",
 subtitle="Here is your learning platform overview for today — October 9, 2026",
 search="Search courses, students…", addLabel="Add Course", entity="Curso",
 notif="", notifText="Sem notificações novas.",
 sideFoot="<b>v2.4.1</b>",
 menu=M(("Dashboard","grid"),("Courses","book"),("Students","users"),("Instructors","cap"),
        ("Assignments","doc"),("Certificates","award"),("Reports","report"),("Settings","gear")),
 kpis=[dict(icon="users",label="TOTAL STUDENTS",value="1,248",sub='<span class="up">+12.5% ↑</span><br>vs last month'),
       dict(icon="book",label="ACTIVE COURSES",value="32",sub='<span class="up">+3 ↑</span><br>New this month'),
       dict(icon="award",label="COMPLETION RATE",value="78%",sub='<span class="up">+5.2% ↑</span><br>vs last month'),
       dict(icon="cap",label="INSTRUCTORS",value="24",sub='<span class="up">+2 ↑</span><br>New instructors')],
 middle=panel2("Course Progress","Cursos em andamento", courses_html,
   "Student Stats","Active 68% · Inactive 32%",
   donut([("Active",68,"#0284c7","849 students"),("Inactive",32,"#cbd5e1","399 students")],"1,248","Total Students")),
 tableTitle="Recent Assignments", tableSub="View All →", preview=6,
 columns=[dict(key="name",label="Assignment",ph="Assignment name"),
   dict(key="status",label="Status",pill=True,options=["Pending Review","Completed","In Progress"]),
   dict(key="due",label="Due",ph="Due Oct 12"),dict(key="subs",label="Submissions",ph="28 submissions")],
 records=[dict(name="React Development Assignment",_sub="Pending Review",status="Pending Review",due="Due Oct 12",subs="28 submissions"),
          dict(name="Database Design Quiz",_sub="Completed",status="Completed",due="Due Oct 7",subs="45 submissions"),
          dict(name="Machine Learning Lab",_sub="In Progress",status="In Progress",due="Due Oct 15",subs="19 submissions")],
 foto="Foto 10 — tema claro azul-céu, Welcome back Spencer, 4 KPIs (1,248 alunos, 32 cursos, 78% conclusão, 24 instrutores), Course Progress, Student Stats em donut, Recent Assignments.",
 inferido="Módulos Courses/Students/etc. como lista buscável com cadastro local usando as colunas de assignments/cursos visíveis.",
))

# 11 Event Management Platform
SYSTEMS.append(dict(
 num=11, slug="sistema-011-event-management-platform", name="Event Management Platform", logo="calendar",
 theme="light-violet", title="Dashboard", subtitle="Welcome back, Spencer · Here's what's happening today",
 search="Search events, attendees…", addLabel="Add Event", entity="Evento",
 notif="", notifText="Sem notificações novas.",
 sideFoot="<b>Spencer</b> · Admin",
 menu=M(("Dashboard","grid"),("Events","calendar"),("Attendees","users"),("Tickets","card"),
        ("Venues","pin"),("Sponsors","users"),("Analytics","chart"),("Settings","gear")),
 kpis=[dict(icon="chart",label="Total Events",value="24",sub='<span class="up">+ 3 this month</span>'),
       dict(icon="card",label="Tickets Sold",value="1,248",sub='<span class="up">+12% vs last month</span>'),
       dict(icon="money",label="Revenue",value="$48,920",sub='<span class="up">+8.2% vs last month</span>'),
       dict(icon="users",label="Active Attendees",value="983",sub='<span class="up">+5.1% vs last month</span>')],
 middle=panel2("Ticket Sales","Last 30 days · October 2024 · Peak 356 · ● Online Sales · 756 · 60% ● Onsite Sales · 375 · 30% ● Discounted · 117 · 10%",
   line_chart([80,150,210,170,120,90,150,175,260,356],["Oct 1","Oct 8","Oct 15","Oct 22","Oct 29","","","","",""],"#6366f1"),
   "Event Calendar","October 2024", calendar_oct2024(18)),
 bottom='<section class="glass panel"><div class="panel-head"><div><h3>Upcoming Events</h3>'
   '<p class="sub">See all →</p></div></div>'
   + list_items([dict(icon="calendar",title="TechConf 2024",sub="Oct 14 · 120 attendees · Grand Hall",end="120"),
                 dict(icon="users",title="Design Meetup",sub="Oct 18 · 64 attendees · Studio 12",end="64"),
                 dict(icon="flag",title="Product Launch",sub="Oct 25 · 210 attendees · Convention Center",end="210")])
   + '</section>',
 tableTitle="Events", tableSub="Upcoming Events da foto", preview=6,
 columns=[dict(key="name",label="Event",ph="Event name"),dict(key="date",label="Date",ph="Oct 14"),
   dict(key="attendees",label="Attendees",ph="120"),dict(key="venue",label="Venue",ph="Grand Hall"),
   dict(key="status",label="Status",pill=True,options=["Scheduled","Active","Completed"])],
 records=[dict(name="TechConf 2024",_sub="Grand Hall",date="Oct 14",attendees="120 attendees",venue="Grand Hall",status="Scheduled"),
          dict(name="Design Meetup",_sub="Studio 12",date="Oct 18",attendees="64 attendees",venue="Studio 12",status="Scheduled"),
          dict(name="Product Launch",_sub="Convention Center",date="Oct 25",attendees="210 attendees",venue="Convention Center",status="Scheduled")],
 foto="Foto 11 — tema claro roxo/azul, KPIs de eventos/ingressos/receita/participantes, gráfico Ticket Sales 30 dias (pico 356), calendário de outubro/2024, Upcoming Events.",
 inferido="Números do calendário na foto estão embaralhados/repetidos; usado o calendário real de outubro/2024 com dia 18 destacado como na foto. Pontos da curva estimados.",
))

# 12 Order Management System
SYSTEMS.append(dict(
 num=12, slug="sistema-012-order-management-system", name="Order Management System", logo="layers",
 theme="dark-warehouse", title="Order Management System", subtitle="Spencer · Admin · Online",
 search="Search orders, customers…", addLabel="Add Order", entity="Pedido",
 notif="", notifText="36 envios pendentes.",
 sideFoot="<b>v2.4.1 · Pro Plan</b><br>Upgrade to Pro",
 menu=M(("Dashboard","grid"),("Orders","doc"),("Customers","users"),("Products","box"),
        ("Payments","card"),("Shipping","truck"),("Returns","refresh"),("Settings","gear")),
 kpis=[dict(icon="chart",label="Total Orders",value="1,248",sub='<span class="up">+12.5% vs last month ↑</span>'),
       dict(icon="money",label="Revenue",value="$84,392",sub='<span class="up">+8.2% vs last month ↑</span>'),
       dict(icon="truck",label="Pending Shipments",value="36",sub='<span class="down">-3 since yesterday</span>'),
       dict(icon="refresh",label="Returns",value="14",sub='<span class="down">-5.1% vs last month</span>')],
 middle='<section class="glass panel"><div class="panel-head"><div><h3>Revenue Overview</h3>'
   '<p class="sub">Last 7 Days · Average: $12,056 · Peak: $15,920 on Oct 08 · +8.2%</p></div></div>'
   + line_chart([8200,9100,12400,14200,10800,13600,15920],["Oct 02","Oct 03","Oct 04","Oct 05","Oct 06","Oct 07","Oct 08"],"#2dd4bf")
   + '</section>',
 tableTitle="Recent Orders", tableSub="Last 6 transactions · Filter · Export", preview=6,
 columns=[dict(key="name",label="Order ID",ph="#ORD-10284"),dict(key="customer",label="Customer",ph="Customer"),
   dict(key="product",label="Product",ph="Product"),
   dict(key="status",label="Status",pill=True,options=["Delivered","Processing","Shipped","Returned"]),
   dict(key="amount",label="Amount",ph="$199.00"),dict(key="date",label="Date",ph="Oct 08, 2024")],
 records=[dict(name="#ORD-10284",_sub="Emma Rodriguez",customer="Emma Rodriguez",product="Wireless Headphones",status="Delivered",amount="$199.00",date="Oct 08, 2024"),
          dict(name="#ORD-10283",_sub="Liam Chen",customer="Liam Chen",product="Smart Watch Pro",status="Processing",amount="$329.00",date="Oct 08, 2024"),
          dict(name="#ORD-10282",_sub="Noah Patel",customer="Noah Patel",product="Gaming Keyboard",status="Shipped",amount="$89.50",date="Oct 07, 2024"),
          dict(name="#ORD-10281",_sub="Olivia Kim",customer="Olivia Kim",product="USB-C Hub",status="Delivered",amount="$45.00",date="Oct 07, 2024"),
          dict(name="#ORD-10280",_sub="James Wilson",customer="James Wilson",product="MacBook Sleeve",status="Returned",amount="$29.99",date="Oct 06, 2024"),
          dict(name="#ORD-10279",_sub="Sophia Martinez",customer="Sophia Martinez",product="Phone Charger",status="Delivered",amount="$24.99",date="Oct 06, 2024")],
 foto="Foto 12 — tema escuro azul, KPIs de pedidos/receita/envios/devoluções, tabela Recent Orders com 6 pedidos, gráfico Revenue Overview 7 dias.",
 inferido="Pontos diários do gráfico estimados a partir da média e do pico transcritos.",
))

# 13 Task Management System
SYSTEMS.append(dict(
 num=13, slug="sistema-013-task-management-system", name="Task Management System", brandSub="TMS", logo="box",
 theme="dark-warehouse", title="Task Management System", subtitle="Spencer · Admin · Online",
 search="Search tasks, projects…", addLabel="New Task", entity="Tarefa",
 notif="", notifText="6 tarefas atrasadas.",
 sideFoot="<b>TMS</b><br>74 of 128 tasks completed",
 menu=M(("Dashboard","grid"),("My Tasks","doc"),("Projects","folder"),("Calendar","calendar"),
        ("Teams","users"),("Time Tracking","clock"),("Reports","report"),("Settings","gear")),
 kpis=[dict(icon="doc",label="Total Tasks",value="128",sub='<span class="up">↗12 this week</span>'),
       dict(icon="check",label="Completed",value="74",sub='<span class="up">↗ 8 today</span>'),
       dict(icon="clock",label="In Progress",value="32",sub='<span class="warn-t">↗ 3 today</span>'),
       dict(icon="alert",label="Overdue",value="6",sub='<span class="down">-2 from last week</span>')],
 middle='<section class="glass panel"><div class="panel-head"><div><h3>Kanban Board</h3>'
   '<p class="sub">To Do · In Progress · Done</p></div>'
   '<button class="btn" onclick="openModal()">+ New Task</button></div>'
   + kanban([("To Do",3,[dict(title="Design landing page UI",pill="Design",sub="3/5 subtasks",bar=60),
                          dict(title="Research competitor apps",pill="Research",pillcls="gray",sub="Due · Oct 12"),
                          dict(title="Copywriting for hero section",pill="Content",pillcls="amber",sub="Due · Oct 14")]),
             ("In Progress",3,[dict(title="Mobile app onboarding flow",pill="Design",sub="75% · Due today",bar=75),
                                dict(title="Fix auth error bug",pill="Bugfix",pillcls="red",sub="30% · Oct 15 · High priority",bar=30)]),
             ("Done",2,[dict(title="QA testing for payments",pill="Completed · Oct 9",pillcls="green",sub=""),
                         dict(title="Update documentation",pill="Docs",pillcls="gray",sub="Completed · Oct 8")])])
   + '</section>',
 bottom=panel2("Progress Overview","74 of 128 tasks completed · ● Completed 58% ● Remaining 42%",
   donut([("Completed",58,"#0ea5e9","74 tasks"),("Remaining",42,"#334155","54 tasks")],"58%","completed"),
   "Weekly Analytics","↑ 14% increase vs last week",
   vbars([("Mon",8),("Tue",12),("Wed",10),("Thu",14),("Fri",18),("Sat",11),("Sun",7)])),
 tableTitle="Tasks", tableSub="Cartões do Kanban Board da foto", preview=8,
 columns=[dict(key="name",label="Task",ph="Task name"),dict(key="tag",label="Tag",
   options=["Design","Research","Content","Bugfix","Docs"]),
   dict(key="status",label="Status",pill=True,options=["To Do","In Progress","Done","Overdue"]),
   dict(key="progress",label="Progress",bar=True,ph="75%"),dict(key="due",label="Due",ph="Oct 12")],
 records=[dict(name="Design landing page UI",_sub="3/5 subtasks",tag="Design",status="To Do",progress="60%",due="—"),
          dict(name="Research competitor apps",_sub="Research",tag="Research",status="To Do",progress="0%",due="Oct 12"),
          dict(name="Copywriting for hero section",_sub="Content",tag="Content",status="To Do",progress="0%",due="Oct 14"),
          dict(name="Mobile app onboarding flow",_sub="Design",tag="Design",status="In Progress",progress="75%",due="Due today"),
          dict(name="Fix auth error bug",_sub="High priority",tag="Bugfix",status="In Progress",progress="30%",due="Oct 15"),
          dict(name="QA testing for payments",_sub="Completed · Oct 9",tag="Docs",status="Done",progress="100%",due="Oct 9"),
          dict(name="Update documentation",_sub="Docs",tag="Docs",status="Done",progress="100%",due="Oct 8")],
 foto="Foto 13 — tema escuro azul, KPIs de tarefas, Kanban Board (To Do/In Progress/Done), Progress Overview 58%, Weekly Analytics em barras.",
 inferido="Coluna In Progress mostra contador 3 mas só 2 cartões visíveis na foto; mantidos os 2 visíveis e o contador 3.",
))

# 14 Asset Management Dashboard
asset_cards = '<div class="file-grid duas">' + "".join(
  f'<div class="file-card"><span class="pill {pc}">{esc(tag)}</span><b>{esc(n)}</b>'
  f'<small>{esc(sn)}</small><span class="pill {sc}" style="margin-top:8px">{esc(st)}</span>'
  f'<small style="margin-top:8px">{esc(meta)}</small></div>'
  for tag, pc, n, sn, st, sc, meta in [
   ("IT EQUIPMENT","blue","Laptop Pro 16","SN: LT-90428 · HQ · Floor 3","Active","green","Purchased: Mar 12, 2024 · Value: $2,100 · Condition: Good"),
   ("EQUIPMENT","amber","Machinery CX-22","SN: MC-77812 · Warehouse B","Maintenance","amber","Purchased: Jan 08, 2023 · Value: $14,500 · Condition: Service due"),
   ("VEHICLE","blue","Vehicle FL-204","SN: VH-33109 · Site North","Active","green","Purchased: Jul 24, 2023 · Value: $28,900 · Mileage: 12,430 mi"),
   ("IT EQUIPMENT","blue","Monitor 4K Display","SN: MN-55011 · HQ · Floor 2","Active","green","Purchased: May 05, 2024 · Value: $650 · Condition: Good")]) + '</div>'
SYSTEMS.append(dict(
 num=14, slug="sistema-014-asset-management-dashboard", name="Asset Management", brandSub="DASHBOARD", logo="box",
 theme="dark-purple", title="Asset Management Dashboard",
 subtitle="Monitor and manage your assets · Last updated today at 09:42 AM · All locations",
 search="Search assets…", addLabel="Add Asset", entity="Ativo",
 notif="", notifText="97 ativos em manutenção.",
 sideFoot="<b>Spencer</b> · Admin<br>spencer@company.com",
 menu=M(("Overview","grid"),("Assets","box"),("Categories","folder"),("Maintenance","wrench"),
        ("Depreciation","chart"),("Locations","pin"),("Users","users"),("Settings","gear")),
 kpis=[dict(icon="building",label="Total Assets",value="1,248",sub='<span class="up">+32 this month · ↑ 2.6%</span>'),
       dict(icon="check",label="Active Assets",value="1,062",sub='<span class="up">85.1% operational · ↑ 1.3%</span>'),
       dict(icon="wrench",label="In Maintenance",value="97",sub='<span class="warn-t">7.8% of total · ↓ 1.2%</span>'),
       dict(icon="chart",label="Depreciation (YTD)",value="$184.3k",sub='<span class="down">-$12.4k vs last quarter · ↓ 6.3%</span>')],
 middle=panel2("Asset Grid","42 assets · Filters · Sort · View all →", asset_cards,
   "Asset Lifecycle Overview","● Active ● Maintenance ● Retired",
   line_chart([300,620,700,760,940,1080,1120],["Jan","Feb","Mar","Apr","May","Jun","Jul"],"#38bdf8","#fb923c",[180,420,460,520,640,800,860])),
 bottom=panel2("Depreciation by Category","IT Equipment 42% · Machinery 28% · Vehicles 20% · Furniture 10%",
   hbars([("IT",42),("Mach.",28),("Vehic.",20),("Furn.",10)]),
   "Lifecycle Status","● Active 85% ● Maintenance 8% ● Retired 7% · Data synced · Updated 2 minutes ago · Auto-refresh enabled",
   donut([("Active",85,"#38bdf8","85%"),("Maintenance",8,"#fb923c","8%"),("Retired",7,"#a78bfa","7%")],"1,248","Total Assets")),
 tableTitle="Assets", tableSub="Asset Grid da foto", preview=6,
 columns=[dict(key="name",label="Asset",ph="Laptop Pro 16"),dict(key="cat",label="Category",
   options=["IT Equipment","Equipment","Vehicle","Furniture"]),
   dict(key="status",label="Status",pill=True,options=["Active","Maintenance","Retired"]),
   dict(key="value",label="Value",ph="$2,100"),dict(key="location",label="Location",ph="HQ · Floor 3")],
 records=[dict(name="Laptop Pro 16",_sub="SN: LT-90428",cat="IT Equipment",status="Active",value="$2,100",location="HQ · Floor 3"),
          dict(name="Machinery CX-22",_sub="SN: MC-77812",cat="Equipment",status="Maintenance",value="$14,500",location="Warehouse B"),
          dict(name="Vehicle FL-204",_sub="SN: VH-33109",cat="Vehicle",status="Active",value="$28,900",location="Site North"),
          dict(name="Monitor 4K Display",_sub="SN: MN-55011",cat="IT Equipment",status="Active",value="$650",location="HQ · Floor 2")],
 foto="Foto 14 — tema escuro, KPIs de ativos/manutenção/depreciação, Asset Grid com 4 ativos, Asset Lifecycle Overview, Depreciation by Category, Lifecycle Status.",
 inferido="Eixo do gráfico de ciclo de vida parcialmente ilegível na foto; curvas estimadas mantendo Active/Maintenance/Retired.",
))

# 15 Project Management Hub
gantt_rows = [("Landing Page",0,62,"In Progress","blue"),("API Development",0,82,"In Progress","blue"),
              ("Testing & QA",0,96,"Planned","amber"),("Deployment",0,100,"Planned","teal")]
gantt = ('<div class="roadmap"><div class="rm-head"><span></span><span>Oct 9 · Oct 10 · Oct 11 · Oct 12 · '
         'Oct 13 · Oct 14 (Today) · Oct 15 · Oct 16 · Oct 17 · Oct 18 · Oct 19</span><span></span></div>'
         + "".join(f'<div class="rm-row"><b>{n}</b><div class="rm-track"><i style="left:{a}%;width:{b-a}%"></i></div>'
                   f'<span class="pill {c}">{s}</span></div>' for n, a, b, s, c in gantt_rows) + '</div>')
SYSTEMS.append(dict(
 num=15, slug="sistema-015-project-management-hub", name="Central de Gestão de Projetos", logo="layers",
 theme="light", title="Project Management Hub",
 subtitle="Welcome back, Spencer — here is your project overview for Q4",
 search="Search projects, tasks…", addLabel="New Project", entity="Projeto",
 notif="3", notifText="3 notificações do projeto.",
 sideFoot="<b>Spencer</b> · Admin · Online",
 menu=M(("Overview","grid"),("Projects","folder"),("Tasks","doc"),("Timeline","clock"),
        ("Team","users"),("Files","doc"),("Budget","wallet"),("Settings","gear")),
 kpis=[dict(icon="doc",label="To Do",value="3",sub="Kanban Board"),
       dict(icon="refresh",label="In Progress",value="2",sub="Kanban Board"),
       dict(icon="search",label="Review",value="2",sub="Kanban Board"),
       dict(icon="check",label="Done",value="4",sub="Kanban Board")],
 middle='<section class="glass panel"><div class="panel-head"><div><h3>Kanban Board</h3>'
   '<p class="sub">Filter · Board View</p></div>'
   '<button class="btn" onclick="openModal()">+ New Project</button></div>'
   + kanban([("To Do",3,[dict(title="Landing Page Redesign",pill="DESIGN",sub="Oct 12"),
                          dict(title="User Interviews Analysis",pill="RESEARCH",pillcls="gray",sub="2/4 completed · 50%",bar=50),
                          dict(title="Sprint Planning Prep",pill="PLANNING",pillcls="amber",sub="Due Oct 15 · High priority")]),
             ("In Progress",2,[dict(title="API Integration",pill="DEV",sub="60% complete · Oct 14",bar=60),
                                dict(title="Database Schema Update",pill="DEV",sub="3/5 tasks · Oct 16",bar=60)]),
             ("Review",2,[dict(title="Testing Payment Flow",pill="QA",pillcls="amber",sub="4/5 checks done"),
                           dict(title="Mobile App Mockups Review",pill="DESIGN",sub="Requires approval · Oct 13")]),
             ("Done",4,[dict(title="Onboarding Flow",pill="DONE",pillcls="green",sub="4/5 checks done"),
                         dict(title="Onboarding Flow",pill="DONE",pillcls="green",sub="Completed · Oct 10 · Completed · Oct 9")])])
   + '</section>',
 bottom=f'<section class="glass panel"><div class="panel-head"><div><h3>Gantt Chart</h3>'
   f'<p class="sub">Project Timeline · October 2024 · Month · Zoom</p></div></div>{gantt}</section>',
 tableTitle="Projects", tableSub="Cartões do Kanban Board da foto", preview=8,
 columns=[dict(key="name",label="Project / Task",ph="Landing Page Redesign"),dict(key="tag",label="Tag",
   options=["DESIGN","RESEARCH","PLANNING","DEV","QA"]),
   dict(key="status",label="Status",pill=True,options=["To Do","In Progress","Review","Done"]),
   dict(key="progress",label="Progress",bar=True,ph="60%"),dict(key="due",label="Due",ph="Oct 12")],
 records=[dict(name="Landing Page Redesign",_sub="DESIGN",tag="DESIGN",status="To Do",progress="0%",due="Oct 12"),
          dict(name="User Interviews Analysis",_sub="2/4 completed",tag="RESEARCH",status="To Do",progress="50%",due="—"),
          dict(name="Sprint Planning Prep",_sub="High priority",tag="PLANNING",status="To Do",progress="0%",due="Oct 15"),
          dict(name="API Integration",_sub="60% complete",tag="DEV",status="In Progress",progress="60%",due="Oct 14"),
          dict(name="Database Schema Update",_sub="3/5 tasks",tag="DEV",status="In Progress",progress="60%",due="Oct 16"),
          dict(name="Testing Payment Flow",_sub="4/5 checks done",tag="QA",status="Review",progress="80%",due="—"),
          dict(name="Mobile App Mockups Review",_sub="Requires approval",tag="DESIGN",status="Review",progress="0%",due="Oct 13"),
          dict(name="Onboarding Flow",_sub="Completed · Oct 10",tag="DESIGN",status="Done",progress="100%",due="Oct 10")],
 foto="Foto 15 — tema claro, Kanban Board com 4 colunas (To Do/In Progress/Review/Done), Gantt Chart de outubro/2024 com 4 frentes.",
 inferido="Foto não traz KPIs; os 4 cartões do topo usam os contadores das colunas do Kanban. Coluna Done mostra contador 4 com 2 cartões visíveis (Onboarding Flow repetido na foto, mantido).",
))

# 16 Client Management Suite
SYSTEMS.append(dict(
 num=16, slug="sistema-016-client-management-suite", name="Client Management Suite", logo="box",
 theme="light", title="Dashboard Overview", subtitle="Client Management Suite · Spencer · Admin",
 search="Search clients, leads…", addLabel="Add Client", entity="Cliente",
 notif="", notifText="3 contratos vencendo em breve.",
 sideFoot="<b>v2.4.1</b>",
 menu=M(("Dashboard","grid"),("Clients","users"),("Leads","target"),("Invoices","doc"),
        ("Contracts","doc"),("Support","chat"),("Analytics","chart"),("Settings","gear")),
 kpis=[dict(icon="users",label="Total Clients",value="128",sub='<span class="up">↗ +12 this month</span>'),
       dict(icon="target",label="Active Leads",value="42",sub='<span class="up">+5 this week</span>'),
       dict(icon="money",label="Revenue",value="$84.2k",sub='<span class="up">+8.2% vs last month</span>'),
       dict(icon="doc",label="Open Contracts",value="18",sub='<span class="warn-t">3 expiring soon</span>')],
 middle='<section class="glass panel"><div class="panel-head"><div><h3>CRM Pipeline</h3>'
   '<p class="sub">Drag and track deals through your pipeline · Updated today · 11 deals</p></div></div>'
   + kanban([("New Leads",3,[dict(title="Nova Tech",sub="Tech · $12k · Contact: Jamie Lee · 2 days ago"),
                              dict(title="Orion Labs",sub="Healthcare · $8.5k · Contact: Alex Chen · 3 days ago")]),
             ("Contacted",4,[dict(title="Summit Co",sub="Finance · $22k · Contact: Taylor · Today"),
                              dict(title="Bluewave",sub="E-commerce · $15k · Contact: Morgan · Yesterday")]),
             ("Contacted",2,[dict(title="BixelWorks",sub="Software · $22k · Contact: Jordan · 2 days ago"),
                              dict(title="Apex Solutions",sub="Logistics · $9k · Contact: Casey · 1 day ago")]),
             ("Qualified",2,[dict(title="Zenith Corp",sub="SaaS · $30k · Contact: Jordan · 2 days ago"),
                              dict(title="Cloudify",sub="Cloud · $18k · Contact: Robin · 4 days ago")]),
             ("Proposal",2,[dict(title="Vertex Inc",sub="Manufacturing · $45k · Contact: Sam · Sent proposal"),
                             dict(title="Horizon LLC",sub="Retail · $25k · Contact: Avery · Follow-up scheduled")]),
             ("Won",1,[dict(title="Brightpath",sub="Marketing · $20k · Closed · $20k · Won on Oct 6")])])
   + '</section>',
 tableTitle="Clients", tableSub="Negócios do CRM Pipeline da foto", preview=8,
 columns=[dict(key="name",label="Client",ph="Nova Tech"),dict(key="sector",label="Sector",ph="Tech"),
   dict(key="stage",label="Stage",pill=True,options=["New Leads","Contacted","Qualified","Proposal","Won"]),
   dict(key="value",label="Value",ph="$12k"),dict(key="contact",label="Contact",ph="Jamie Lee")],
 records=[dict(name="Nova Tech",_sub="Tech",sector="Tech",stage="New Leads",value="$12k",contact="Jamie Lee"),
          dict(name="Orion Labs",_sub="Healthcare",sector="Healthcare",stage="New Leads",value="$8.5k",contact="Alex Chen"),
          dict(name="Summit Co",_sub="Finance",sector="Finance",stage="Contacted",value="$22k",contact="Taylor"),
          dict(name="Bluewave",_sub="E-commerce",sector="E-commerce",stage="Contacted",value="$15k",contact="Morgan"),
          dict(name="Zenith Corp",_sub="SaaS",sector="SaaS",stage="Qualified",value="$30k",contact="Jordan"),
          dict(name="Cloudify",_sub="Cloud",sector="Cloud",stage="Qualified",value="$18k",contact="Robin"),
          dict(name="Vertex Inc",_sub="Manufacturing",sector="Manufacturing",stage="Proposal",value="$45k",contact="Sam"),
          dict(name="Brightpath",_sub="Marketing",sector="Marketing",stage="Won",value="$20k",contact="—")],
 foto="Foto 16 — tema claro azul, KPIs de clientes/leads/receita/contratos, CRM Pipeline com 6 colunas e 11 negócios.",
 inferido="Foto traz duas colunas 'Contacted' (provável artefato da imagem) e um nome ilegível ('BixelWforke'); mantidas as duas colunas e o nome lido como BixelWorks, sinalizado aqui.",
))

# 17 Content Management System
editor = ('<div class="editor"><label class="pill gray">Title</label>'
  '<input id="cmsTitle" aria-label="Título do artigo" value="Summer Launch Campaign" style="margin-top:8px">'
  '<div class="toolbar"><button onclick="wrapSelection(\'**\',\'**\')"><b>B</b></button>'
  '<button onclick="wrapSelection(\'*\',\'*\')"><i>I</i></button>'
  '<button onclick="wrapSelection(\'<u>\',\'</u>\')"><u>U</u></button>'
  '<button onclick="wrapSelection(\'[\',\'](https://)\')">🔗</button></div>'
  '<textarea id="cmsBody" aria-label="Corpo do artigo">Welcome to our summer launch! We are excited to announce new features rolling '
  'out this season. This update includes enhanced analytics, improved media management, and optimized '
  'performance across all devices. Preview is showing how the article will appear to readers.</textarea>'
  '<p class="sub" style="margin-top:11px">🖼 Cover Image: summer-launch.jpg — 1200×600</p>'
  '<div style="display:flex;gap:10px;flex-wrap:wrap">'
  '<button class="btn" onclick="localStorage.setItem(\'recon-cms-editor\', JSON.stringify({titulo:document.getElementById(\'cmsTitle\').value,corpo:document.getElementById(\'cmsBody\').value})); toast(\'Rascunho salvo neste navegador: \' + document.getElementById(\'cmsTitle\').value)">Save Changes</button>'
  '<button class="btn ghost" onclick="toast(\'Pré-visualização do artigo: \' + document.getElementById(\'cmsTitle\').value)">Preview Live</button></div></div>')
SYSTEMS.append(dict(
 num=17, slug="sistema-017-content-management-system", name="Content Management System", brandSub="CMS · CONTENT MANAGEMENT",
 logo="layers", theme="light", title="Content Management System",
 subtitle="Manage your content, media, and users in one place",
 search="Search content…", addLabel="New Post", entity="Publicação",
 notif="", notifText="Comentário aguardando moderação.",
 sideFoot="<b>Spencer</b> · Admin · Online<br>Version 2.4.1",
 menu=M(("Dashboard","grid"),("Posts","doc"),("Media","layers"),("Pages","doc"),
        ("Users","users"),("Comments","chat"),("Analytics","chart"),("Settings","gear")),
 kpis=[dict(icon="chart",label="Total Posts",value="1,248",sub='<span class="up">↗ +12% this month</span><br>vs last month'),
       dict(icon="search",label="Views",value="34.2k",sub='<span class="up">↗ +8.4% this month</span><br>vs last month'),
       dict(icon="chat",label="Comments",value="892",sub='<span class="up">↑ +5.2% this month</span><br>vs last month'),
       dict(icon="users",label="Active Users",value="412",sub='<span class="up">↑ +3.1% this month</span><br>vs last month')],
 middle=panel2("Editor Preview","Draft · Editing", editor,
   "Quick Activity","System Status · ● Server: Healthy · ● Storage: 68% used",
   list_items([dict(icon="check",title="New post published",sub="“Product Update July” by Spencer · 2 minutes ago",end="●",endcolor="#16a34a"),
               dict(icon="alert",title="Comment pending moderation",sub="“Great insights! Looking forward to this…” · 15 minutes ago",end="●",endcolor="#d97706"),
               dict(icon="layers",title="Media uploaded",sub="summer-banner.png · 32 minutes ago",end="●",endcolor="#2563eb"),
               dict(icon="users",title="User registered",sub="jane.doe@example.com · 1 hour ago",end="●",endcolor="#7c3aed")])),
 tableTitle="Posts", tableSub="Publicações citadas na foto", preview=6,
 columns=[dict(key="name",label="Post",ph="Post title"),dict(key="author",label="Author",ph="Spencer"),
   dict(key="status",label="Status",pill=True,options=["Published","Draft","Pending Review"]),
   dict(key="views",label="Views",ph="34.2k"),dict(key="when",label="When",ph="2 minutes ago")],
 records=[dict(name="Summer Launch Campaign",_sub="Draft · Editing",author="Spencer",status="Draft",views="—",when="Editing"),
          dict(name="Product Update July",_sub="New post published",author="Spencer",status="Published",views="—",when="2 minutes ago")],
 foto="Foto 17 — tema claro, KPIs de publicações/visualizações/comentários/usuários, Editor Preview com rascunho, Quick Activity e System Status.",
 inferido="Editor funcional local (título/corpo editáveis, salvar gera confirmação); sem servidor de publicação.",
))

# 18 Inventory Management Pro
SYSTEMS.append(dict(
 num=18, slug="sistema-018-inventory-management-pro", name="Inventory Management Pro", brandSub="v2.4 · Enterprise",
 logo="box", theme="dark-teal", title="Dashboard",
 subtitle="Overview of your inventory and operations · Updated 2 min ago",
 search="Search products, orders, suppliers…", addLabel="New Order", entity="Pedido",
 notif="3", notifText="3 alertas de estoque.",
 sideFoot="<b>Spencer</b> · Admin<br>spencer@company.com",
 menu=M(("Dashboard","grid"),("Products","box"),("Stock","report"),("Orders","doc"),
        ("Suppliers","truck"),("Warehouses","building"),("Analytics","chart"),("Settings","gear")),
 kpis=[dict(icon="box",label="Total Products",value="1,248",sub='<span class="up">+12% from last month ↑</span>'),
       dict(icon="alert",label="Low Stock",value="23",sub='<span class="down">-4 from yesterday ↓</span>'),
       dict(icon="doc",label="Pending Orders",value="56",sub='<span class="up">+8 today ↑</span>'),
       dict(icon="money",label="Total Value",value="$124,580",sub='<span class="up">+6.2% this month ↑</span>')],
 middle=panel2("Stock Levels Over Time","Last 6 Months · ● In Stock ● Low Stock",
   line_chart([420,560,640,900,720,820,1020,760],["Apr","May","Jun","Jul","Aug","Sep","Oct","Nov"],"#38bdf8","#fbbf24",[120,150,140,210,180,200,240,190]),
   "Inventory Alerts","Alertas do estoque",
   list_items([dict(icon="alert",title="Low stock: USB-C Cable 2m",sub="Only 8 units remaining · Restock",end="⚠",endcolor="#d97706"),
               dict(icon="users",title="New supplier added: TechParts Co.",sub="Pending verification · Review",end="●",endcolor="#2563eb"),
               dict(icon="check",title="Restock completed: Mechanical Keyboard",sub="50 units added · Today, 09:12 AM",end="✓",endcolor="#16a34a")])),
 tableTitle="Recent Orders", tableSub="+ New Order", preview=6,
 columns=[dict(key="name",label="Order ID",ph="#ORD-9821"),dict(key="product",label="Product",ph="Product"),
   dict(key="qty",label="Qty",ph="24"),
   dict(key="status",label="Status",pill=True,options=["Delivered","Processing","Shipped","Pending"]),
   dict(key="date",label="Date",ph="Sep 24, 2024")],
 records=[dict(name="#ORD-9821",_sub="Wireless Headphones",product="Wireless Headphones",qty="24",status="Delivered",date="Sep 24, 2024"),
          dict(name="#ORD-9820",_sub="USB-C Cable 2m",product="USB-C Cable 2m",qty="100",status="Processing",date="Sep 24, 2024"),
          dict(name="#ORD-9819",_sub="Mechanical Keyboard",product="Mechanical Keyboard",qty="12",status="Shipped",date="Sep 23, 2024"),
          dict(name="#ORD-9818",_sub="Monitor 27\" 4K",product="Monitor 27\" 4K",qty="5",status="Pending",date="Sep 23, 2024")],
 foto="Foto 18 — tema escuro teal/azul, KPIs de produtos/estoque baixo/pedidos/valor, Stock Levels Over Time, Recent Orders, Inventory Alerts.",
 inferido="Pontos do gráfico de estoque estimados pela curva (eixo ilegível na foto).",
))

def write_system(s):
    folder = os.path.join(ROOT, s["slug"])
    os.makedirs(folder, exist_ok=True)
    page, css, js = build_html(s)
    page = traduzir_html(page)
    for name, content in [("index.html", page), ("styles.css", css), ("app.js", js)]:
        with open(os.path.join(folder, name), "w", encoding="utf-8") as f:
            f.write(content)
    menu_labels = ", ".join(m["label"] for m in s["menu"])
    with open(os.path.join(folder, "README.md"), "w", encoding="utf-8") as f:
        f.write(traduzir(f"""# {s['name']} — Sistema {s['num']:03d} reconstruído

Reconstrução fiel da foto {s['num']} (engenharia reversa visual), sem marca d'água nem elementos de rede social.

## Como rodar
Abra `index.html` no navegador (funciona offline, sem instalar nada).
Ou sirva a pasta: `python3 -m http.server 8000` e acesse http://localhost:8000

## O que funciona
- Menu lateral navegável: {menu_labels}.
- Painel com indicadores, gráficos e tabela exatamente como transcritos da foto.
- Busca global filtrando registros; ordenação clicando nos cabeçalhos.
- Cadastro de novo registro (botão "+ {s['addLabel']}") com validação: campo principal obrigatório, duplicado rejeitado, e-mail e percentuais validados.
- Edição de registro (botão ✎) e exclusão (botão ···, com confirmação).
- Busca global, filtro por status, ordenação crescente/decrescente e paginação nos módulos.
- Exportação e importação CSV (importação valida cabeçalho e ignora duplicados, com relatório).
- Estatísticas do módulo calculadas dos registros salvos; botão para restaurar os dados originais da foto.
- Persistência local no navegador (localStorage, chave `recon-{s['slug']}`).

## Arquivos
- `index.html` — estrutura e conteúdo transcrito da foto
- `styles.css` — identidade visual própria deste sistema (glassmorphism da foto)
- `app.js` — navegação, busca, cadastro, exclusão, ordenação, exportação
- `ANALISE.md` — mapa da foto, evidência visual × inferência

## Limites honestos
Sem backend: dados ficam no navegador. Ver `ANALISE.md` para o que foi inferido.
"""))
    with open(os.path.join(folder, "ANALISE.md"), "w", encoding="utf-8") as f:
        f.write(f"""# Análise — Sistema {s['num']:03d}: {s['name']}

## Evidência visual (foto {s['num']})
{s['foto']}

Usuário exibido: Spencer (Admin · Online). Avatar da foto substituído por inicial "S"
(não reproduzimos rosto de pessoa real nem marca d'água da publicação).

## Inferido (não visível na foto)
{s['inferido']}

## Não reproduzido de propósito
Marca d'água, @ de usuário e qualquer elemento da plataforma onde a foto foi publicada.
""")
    return folder

if __name__ == "__main__":
    import sys
    only = int(sys.argv[1]) if len(sys.argv) > 1 else None
    for s in SYSTEMS:
        if only and s["num"] != only:
            continue
        print(write_system(s))
