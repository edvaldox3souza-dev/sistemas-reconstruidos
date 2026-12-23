
const CFG = {"slug": "sistema-002-product-management-studio", "name": "Product Management Studio", "entity": "Produto", "columns": [{"key": "name", "label": "Product", "ph": "Product name"}, {"key": "owner", "label": "Owner", "ph": "Owner"}, {"key": "status", "label": "Status", "pill": true, "options": ["In Progress", "Planned", "Completed"]}, {"key": "progress", "label": "Progress", "bar": true, "ph": "68%"}, {"key": "due", "label": "Due", "ph": "Q2 2025"}], "records": [{"name": "Mobile App v3.0", "_sub": "Q4 2024 → Q2 2025", "owner": "Spencer", "status": "In Progress", "progress": "68%", "due": "Q2 2025"}, {"name": "AI Insights Engine", "_sub": "Q1 2025 → Q3 2025", "owner": "Spencer", "status": "Planned", "progress": "22%", "due": "Q3 2025"}, {"name": "Payments Integration", "_sub": "Q2 2025 → Q3 2025", "owner": "Spencer", "status": "Planned", "progress": "48%", "due": "Q3 2025"}, {"name": "Beta Release", "_sub": "Milestone", "owner": "Spencer", "status": "Completed", "progress": "100%", "_barSub": "On track", "due": "Jan 15, 2025"}, {"name": "Public Launch", "_sub": "Milestone", "owner": "Spencer", "status": "Planned", "progress": "0%", "due": "Jun 01, 2025"}, {"name": "Enterprise SSO", "_sub": "Milestone", "owner": "Spencer", "status": "Planned", "progress": "0%", "due": "Aug 20, 2025"}], "previewRows": 6, "menu": [{"view": "dashboard", "label": "Overview"}, {"view": "module", "label": "Products"}, {"view": "module", "label": "Roadmap"}, {"view": "module", "label": "Features"}, {"view": "module", "label": "Sprints"}, {"view": "module", "label": "Feedback"}, {"view": "module", "label": "Analytics"}, {"view": "module", "label": "Settings"}]};
const $ = s => document.querySelector(s);
const $$ = s => [...document.querySelectorAll(s)];
const storeKey = "recon-" + CFG.slug;
let records = load();
function load(){ try{ const r = JSON.parse(localStorage.getItem(storeKey));
  if(Array.isArray(r) && r.length) return r; }catch(e){} return structuredClone(CFG.records); }
function save(){ localStorage.setItem(storeKey, JSON.stringify(records)); }
function toast(msg){ const t=$("#toast"); t.textContent=msg; t.classList.add("on");
  clearTimeout(t._h); t._h=setTimeout(()=>t.classList.remove("on"),3200); }
function esc(s){ return String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c])); }
function initials(name){ return name.split(/\s+/).filter(Boolean).slice(0,2).map(w=>w[0]).join("").toUpperCase(); }
function pillClass(v){ v=String(v).toLowerCase();
  if(/(active|ativo|paid|pago|completed|conclu|excellent|mitigated|on track|100%)/.test(v)) return "green";
  if(/(leave|pending|pendente|review|scheduled|planned|high|alto)/.test(v)) return "amber";
  if(/(expired|expirado|critical|crítico|overdue|atrasado|inactive|inativo)/.test(v)) return "red";
  if(/(progress|andamento)/.test(v)) return "blue"; return "gray"; }

function renderTable(tbodySel, rows){
  const tb = $(tbodySel); if(!tb) return;
  if(!rows.length){ tb.innerHTML = `<tr><td colspan="9" class="empty">Nenhum registro encontrado.</td></tr>`; return; }
  tb.innerHTML = rows.map(r=>{
    const i = records.indexOf(r);
    return `<tr>${CFG.columns.map((c,ci)=>{
      const v = r[c.key] ?? "";
      if(ci===0) return `<td><div class="cell-main"><div class="avatar">${esc(initials(String(v)))}</div>
        <div><b>${esc(v)}</b>${r._sub?`<small>${esc(r._sub)}</small>`:""}</div></div></td>`;
      if(c.pill) return `<td><span class="pill ${pillClass(v)}">${esc(v)}</span></td>`;
      if(c.bar) return `<td><b>${esc(v)}</b><div class="bar"><i style="width:${Math.min(100,parseFloat(v)||0)}%"></i></div>
        ${r._barSub?`<small style="color:var(--muted)">${esc(r._barSub)}</small>`:""}</td>`;
      return `<td>${esc(v)}</td>`;}).join("")}
      <td><button class="row-act" title="Excluir registro" onclick="delRecord(${i})">···</button></td></tr>`;
  }).join("");
}
function renderAll(){
  const q = ($("#globalSearch")?.value || "").toLowerCase();
  const rows = records.filter(r => JSON.stringify(r).toLowerCase().includes(q));
  renderTable("#mainRows", rows.slice(0, CFG.previewRows || 8));
  renderTable("#moduleRows", rows);
  const c = $("#recCount"); if(c) c.textContent = rows.length + " registro(s)";
}
function delRecord(i){ const name = records[i][CFG.columns[0].key];
  if(!confirm("Excluir \"" + name + "\"?")) return;
  records.splice(i,1); save(); renderAll(); toast("Registro excluído: " + name); }
function openModal(){ $("#modalBg").classList.add("on"); $("#f0").focus(); }
function closeModal(){ $("#modalBg").classList.remove("on"); $("#addForm").reset(); }
function submitAdd(ev){ ev.preventDefault();
  const rec = {}; let ok = true;
  CFG.columns.forEach((c,i)=>{ const el = $("#f"+i); rec[c.key] = el.value.trim();
    if(i===0 && !rec[c.key]) ok=false; });
  if(!ok){ toast("Preencha o primeiro campo."); return; }
  records.unshift(rec); save(); renderAll(); closeModal();
  toast(CFG.entity + " adicionado(a): " + rec[CFG.columns[0].key]); }
function exportCSV(){
  const head = CFG.columns.map(c=>c.label).join(";");
  const lines = records.map(r=>CFG.columns.map(c=>'"'+String(r[c.key]??"").replace(/"/g,'""')+'"').join(";"));
  const blob = new Blob(["\ufeff"+head+"\n"+lines.join("\n")],{type:"text/csv;charset=utf-8"});
  const a=document.createElement("a"); a.href=URL.createObjectURL(blob);
  a.download=CFG.slug+".csv"; a.click(); URL.revokeObjectURL(a.href);
  toast("CSV exportado com " + records.length + " registro(s)."); }
function go(view, btn, label){
  $$(".view").forEach(v=>v.classList.toggle("on", v.id==="view-"+view));
  $$(".nav-btn").forEach(b=>b.classList.toggle("active", b===btn));
  if(label && view!=="dashboard"){ $("#moduleTitle").textContent=label;
    $("#moduleSub").textContent = CFG.name + " · módulo " + label; }
  window.scrollTo({top:0,behavior:"smooth"}); }
document.addEventListener("DOMContentLoaded", ()=>{
  renderAll();
  $("#globalSearch")?.addEventListener("input", renderAll);
  $("#addForm")?.addEventListener("submit", submitAdd);
  $("#modalBg")?.addEventListener("click", e=>{ if(e.target.id==="modalBg") closeModal(); });
  $$("th[data-k]").forEach(th=>th.addEventListener("click", ()=>{
    const k=th.dataset.k;
    records.sort((a,b)=>String(a[k]??"").localeCompare(String(b[k]??""),"pt-BR",{numeric:true}));
    renderAll(); toast("Ordenado por " + th.textContent.trim()); }));
});
