import re
p = '_gerador/gerar.py'; s = open(p).read()

# ---------- JS novo (edição, importação, paginação, filtro, validação, segurança) ----------
novo_js = r'''JS = r"""
const CFG = __CFG__;
const $ = s => document.querySelector(s);
const $$ = s => [...document.querySelectorAll(s)];
const storeKey = "recon-" + CFG.slug;
const PAGE_SIZE = 8;
let page = 1, editIndex = -1, sortKey = null, sortDir = 1;
let records = load();
function load(){ try{ const raw = localStorage.getItem(storeKey);
  if(raw !== null){ const r = JSON.parse(raw); if(Array.isArray(r)) return r; } }catch(e){}
  return structuredClone(CFG.records); }
function save(){ localStorage.setItem(storeKey, JSON.stringify(records)); }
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
function filtered(){
  const q = ($("#globalSearch")?.value || "").toLowerCase();
  const f = $("#statusFilter")?.value || "";
  const sc = statusCol();
  return records.filter(r => JSON.stringify(r).toLowerCase().includes(q)
    && (!f || !sc || String(r[sc.key]??"") === f)); }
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
      if(c.bar) return `<td><b>${esc(v)}</b><div class="bar"><i style="width:${Math.min(100,Math.max(0,parseFloat(v)||0))}%"></i></div>
        ${r._barSub?`<small style="color:var(--muted)">${esc(r._barSub)}</small>`:""}</td>`;
      return `<td>${esc(v)}</td>`;}).join("")}
      <td style="white-space:nowrap"><button class="row-act" title="Editar registro" aria-label="Editar registro" onclick="editRecord(${i})">✎</button>
      <button class="row-act" title="Excluir registro" aria-label="Excluir registro" onclick="delRecord(${i})">···</button></td></tr>`;
  }).join("");
}
function renderStats(){
  const el = $("#moduleStats"); if(!el) return;
  const sc = statusCol(); let txt = "Total salvo neste navegador: " + records.length + " registro(s).";
  if(sc){ const counts = {};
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
  renderStats(); }
function prevPage(){ if(page>1){ page--; renderAll(); } }
function nextPage(){ page++; renderAll(); }
function delRecord(i){ const name = records[i][CFG.columns[0].key];
  if(!confirm("Excluir \"" + name + "\"?")) return;
  records.splice(i,1); save(); renderAll(); toast("Registro excluído: " + name); }
function openModal(){ editIndex = -1; $("#addForm").reset();
  $("#modalTitle").textContent = CFG.addLabel || "Adicionar";
  $("#modalBg").classList.add("on"); $("#f0").focus(); }
function editRecord(i){ editIndex = i;
  CFG.columns.forEach((c,ci)=>{ $("#f"+ci).value = records[i][c.key] ?? ""; });
  $("#modalTitle").textContent = "Editar " + CFG.entity;
  $("#modalBg").classList.add("on"); $("#f0").focus(); }
function closeModal(){ $("#modalBg").classList.remove("on"); $("#addForm").reset(); editIndex = -1; }
function validate(rec){
  const mainKey = CFG.columns[0].key;
  if(!rec[mainKey]) return "Preencha o primeiro campo (" + CFG.columns[0].label + ").";
  const dup = records.some((r,i)=> i!==editIndex &&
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
  if(editIndex >= 0){ records[editIndex] = rec; toast(CFG.entity + " atualizado(a): " + rec[CFG.columns[0].key]); }
  else { records.unshift(rec); toast(CFG.entity + " adicionado(a): " + rec[CFG.columns[0].key]); }
  save(); page = 1; renderAll(); closeModal(); }
function csvCell(v){ let t = String(v ?? "");
  if(/^[=+\-@\t\r]/.test(t)) t = "'" + t;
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
  for(let i=0;i<text.length;i++){ const ch = text[i];
    if(quoted){ if(ch==='"'){ if(text[i+1]==='"'){ cell+='"'; i++; } else quoted=false; } else cell+=ch; }
    else if(ch==='"') quoted = true;
    else if(ch===";" || ch===","){ row.push(cell); cell=""; }
    else if(ch==="\n" || ch==="\r"){ if(ch==="\r" && text[i+1]==="\n") i++;
      row.push(cell); cell=""; if(row.some(c=>c.trim())) rows.push(row); row=[]; }
    else cell+=ch; }
  row.push(cell); if(row.some(c=>c.trim())) rows.push(row);
  return rows; }
function importCSV(input){
  const file = input.files && input.files[0]; if(!file) return;
  file.text().then(text=>{
    const rows = parseCSV(text);
    if(rows.length < 2){ toast("CSV sem registros para importar."); input.value=""; return; }
    const header = rows[0].map(h=>h.trim().toLowerCase());
    const idx = CFG.columns.map(c=>header.indexOf(c.label.toLowerCase()));
    if(idx[0] < 0){ toast("CSV inválido: falta a coluna \"" + CFG.columns[0].label + "\"."); input.value=""; return; }
    let added = 0, skipped = 0;
    rows.slice(1).forEach(cols=>{
      const rec = {};
      CFG.columns.forEach((c,i)=>{ rec[c.key] = idx[i]>=0 ? (cols[idx[i]]||"").trim() : ""; });
      const savedEdit = editIndex; editIndex = -1;
      const err = validate(rec); editIndex = savedEdit;
      if(err){ skipped++; return; }
      records.push(rec); added++; });
    save(); page = 1; renderAll(); input.value = "";
    toast("Importação concluída: " + added + " adicionado(s), " + skipped + " ignorado(s).");
  }).catch(()=>toast("Não foi possível ler o arquivo CSV.")); }
function restoreSeed(){
  if(!confirm("Restaurar os registros originais da foto? As alterações locais serão apagadas.")) return;
  records = structuredClone(CFG.records); save(); page = 1; renderAll();
  toast("Registros originais restaurados."); }
function wrapSelection(before, after){
  const ta = $("#cmsBody"); if(!ta) return;
  const a = ta.selectionStart, b = ta.selectionEnd;
  const sel = ta.value.slice(a,b) || "texto";
  ta.value = ta.value.slice(0,a) + before + sel + after + ta.value.slice(b);
  ta.focus(); ta.setSelectionRange(a+before.length, a+before.length+sel.length); }
function go(view, btn, label){
  $$(".view").forEach(v=>v.classList.toggle("on", v.id==="view-"+view));
  $$(".nav-btn").forEach(b=>b.classList.toggle("active", b===btn));
  if(label && view!=="dashboard"){ $("#moduleTitle").textContent=label;
    $("#moduleSub").textContent = CFG.name + " · módulo " + label; }
  window.scrollTo({top:0,behavior:"smooth"}); }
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
  document.addEventListener("keydown", e=>{ if(e.key==="Escape") closeModal(); });
  $$("th[data-k]").forEach(th=>th.addEventListener("click", ()=>{
    const k = th.dataset.k;
    sortDir = (sortKey === k) ? -sortDir : 1; sortKey = k;
    records.sort((a,b)=>sortDir*String(a[k]??"").localeCompare(String(b[k]??""),"pt-BR",{numeric:true}));
    save(); renderAll();
    toast("Ordenado por " + th.textContent.trim() + (sortDir>0 ? " (crescente)" : " (decrescente)")); }));
});
"""
'''
s = re.sub(r'JS = r""".*?\n"""', lambda m: novo_js.strip(), s, flags=re.S, count=1)

# ---------- HTML: filtro, importar, paginação, estatísticas, título do modal ----------
s = s.replace('''          <div style="display:flex;gap:9px;flex-wrap:wrap">
            <button class="btn ghost" onclick="exportCSV()">Export CSV</button>
            <button class="btn" onclick="openModal()">+ {esc(s['addLabel'] or 'Add')}</button>
          </div></div>
        <div style="overflow-x:auto"><table><thead><tr>{ths}</tr></thead>
        <tbody id="mainRows"></tbody></table></div>''',
'''          <div style="display:flex;gap:9px;flex-wrap:wrap">
            <button class="btn ghost" onclick="exportCSV()">Export CSV</button>
            <button class="btn" onclick="openModal()">+ {esc(s['addLabel'] or 'Add')}</button>
          </div></div>
        <div style="overflow-x:auto"><table><thead><tr>{ths}</tr></thead>
        <tbody id="mainRows"></tbody></table></div>
        <p class="sub">✎ edita · ··· exclui · clique num cabeçalho para ordenar. Filtro, importação e paginação completos ficam nos módulos do menu.</p>''')

s = s.replace('''          <div style="display:flex;gap:9px;flex-wrap:wrap;align-items:center">
            <span class="pill blue" id="recCount"></span>
            <button class="btn ghost" onclick="exportCSV()">Export CSV</button>
            <button class="btn" onclick="openModal()">+ {esc(s['addLabel'] or 'Add')}</button>
          </div></div>
        <p class="sub">Busca no topo filtra esta lista. Clique num cabeçalho para ordenar. ··· exclui o registro. Alterações ficam salvas neste navegador.</p>
        <div style="overflow-x:auto"><table><thead><tr>{ths}</tr></thead>
        <tbody id="moduleRows"></tbody></table></div>''',
'''          <div style="display:flex;gap:9px;flex-wrap:wrap;align-items:center">
            <span class="pill blue" id="recCount"></span>
            <select id="statusFilter" aria-label="Filtrar por status" style="padding:10px 12px;border-radius:12px;border:1px solid var(--line);background:var(--glass2);color:var(--ink)"></select>
            <label class="btn ghost" style="cursor:pointer">Importar CSV<input type="file" accept=".csv,text/csv" hidden onchange="importCSV(this)"></label>
            <button class="btn ghost" onclick="exportCSV()">Export CSV</button>
            <button class="btn ghost" onclick="restoreSeed()">Restaurar dados da foto</button>
            <button class="btn" onclick="openModal()">+ {esc(s['addLabel'] or 'Add')}</button>
          </div></div>
        <p class="sub" id="moduleStats"></p>
        <p class="sub">Busca no topo e filtro acima filtram esta lista. Clique num cabeçalho para ordenar (clique de novo inverte). ✎ edita, ··· exclui. Alterações ficam salvas neste navegador e valem para todos os módulos.</p>
        <div style="overflow-x:auto"><table><thead><tr>{ths}</tr></thead>
        <tbody id="moduleRows"></tbody></table></div>
        <div style="display:flex;gap:10px;align-items:center;margin-top:13px">
          <button class="btn ghost" id="pagePrev" onclick="prevPage()">← Anterior</button>
          <span class="sub" id="pageInfo"></span>
          <button class="btn ghost" id="pageNext" onclick="nextPage()">Próxima →</button>
        </div>''')

s = s.replace('<h3>{esc(s[\'addLabel\'] or \'Add\')}</h3>',
              '<h3 id="modalTitle">{esc(s[\'addLabel\'] or \'Add\')}</h3>')

# editor CMS: formatação real + salvar de verdade no navegador
s = s.replace("onclick=\"toast(\\'Negrito aplicado no editor.\\')\"", "onclick=\"wrapSelection('**','**')\"")
s = s.replace("onclick=\"toast(\\'Itálico aplicado no editor.\\')\"", "onclick=\"wrapSelection('*','*')\"")
s = s.replace("onclick=\"toast(\\'Sublinhado aplicado no editor.\\')\"", "onclick=\"wrapSelection('<u>','</u>')\"")
s = s.replace("onclick=\"toast(\\'Link inserido no editor.\\')\"", "onclick=\"wrapSelection('[','](https://)')\"")
s = s.replace("onclick=\"toast(\\'Alterações salvas: \\' + document.getElementById(\\'cmsTitle\\').value)\"",
              "onclick=\"localStorage.setItem('recon-cms-editor', JSON.stringify({titulo:document.getElementById('cmsTitle').value,corpo:document.getElementById('cmsBody').value})); toast('Rascunho salvo neste navegador: ' + document.getElementById('cmsTitle').value)\"")
s = s.replace("onclick=\"toast(\\'Pré-visualização ao vivo do artigo.\\')\"",
              "onclick=\"toast('Pré-visualização: ' + document.getElementById('cmsTitle').value + ' — ' + document.getElementById('cmsBody').value.slice(0,90) + '…')\"")

open(p, 'w').write(s)
import ast; ast.parse(s); print('patch ok')
