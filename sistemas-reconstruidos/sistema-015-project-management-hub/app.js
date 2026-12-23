
const CFG = {"slug": "sistema-015-project-management-hub", "name": "Central de Gestão de Projetos", "entity": "Projeto", "addLabel": "Novo Projeto", "columns": [{"key": "name", "label": "Projeto / Tarefa", "ph": "Redesign da Página Inicial"}, {"key": "tag", "label": "Etiqueta", "options": ["DESIGN", "RESEARCH", "PLANNING", "DEV", "QA"]}, {"key": "status", "label": "Status", "pill": true, "options": ["A Fazer", "Em Andamento", "Revisão", "Concluído"]}, {"key": "progress", "label": "Progresso", "bar": true, "ph": "60%"}, {"key": "due", "label": "Prazo", "ph": "12 de out."}], "records": [{"name": "Redesign da Página Inicial", "_sub": "DESIGN", "tag": "DESIGN", "status": "A Fazer", "progress": "0%", "due": "12 de out."}, {"name": "Análise de Entrevistas com Usuários", "_sub": "2/4 concluído", "tag": "RESEARCH", "status": "A Fazer", "progress": "50%", "due": "—"}, {"name": "Preparação do Planejamento da Sprint", "_sub": "Alta prioridade", "tag": "PLANNING", "status": "A Fazer", "progress": "0%", "due": "15 de out."}, {"name": "Integração de API", "_sub": "60% concluído", "tag": "DEV", "status": "Em Andamento", "progress": "60%", "due": "14 de out."}, {"name": "Atualização do Esquema do Banco de Dados", "_sub": "3/5 tarefas", "tag": "DEV", "status": "Em Andamento", "progress": "60%", "due": "16 de out."}, {"name": "Teste do Fluxo de Pagamento", "_sub": "4/5 verificações feitas", "tag": "QA", "status": "Revisão", "progress": "80%", "due": "—"}, {"name": "Revisão das Telas do Aplicativo", "_sub": "Requer aprovação", "tag": "DESIGN", "status": "Revisão", "progress": "0%", "due": "13 de out."}, {"name": "Fluxo de Boas-Vindas", "_sub": "Concluído · 10 de out.", "tag": "DESIGN", "status": "Concluído", "progress": "100%", "due": "10 de out."}], "previewRows": 8, "menu": [{"view": "dashboard", "label": "Visão Geral"}, {"view": "module", "label": "Projetos"}, {"view": "module", "label": "Tarefas"}, {"view": "module", "label": "Linha do Tempo"}, {"view": "module", "label": "Equipe"}, {"view": "module", "label": "Arquivos"}, {"view": "module", "label": "Orçamento"}, {"view": "module", "label": "Configurações"}]};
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
