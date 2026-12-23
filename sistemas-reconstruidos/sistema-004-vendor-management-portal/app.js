
const CFG = {"slug": "sistema-004-vendor-management-portal", "name": "Vendor Management Portal", "entity": "Fornecedor", "columns": [{"key": "name", "label": "Vendor", "ph": "Vendor name"}, {"key": "cat", "label": "Category", "ph": "Category"}, {"key": "status", "label": "Status", "pill": true, "options": ["Active", "Pending Review", "Inactive"]}, {"key": "rating", "label": "Rating", "ph": "4.8 (132)"}, {"key": "spend", "label": "Total Spend", "ph": "$24,500"}, {"key": "renewal", "label": "Renewal", "ph": "Jan 22, 2026"}], "records": [{"name": "Acme Supplies Co.", "_sub": "AC", "cat": "Office & Facilities", "status": "Active", "rating": "4.8 (132) ★★★★★", "spend": "$24,500", "renewal": "—"}, {"name": "GlobalTech Industries", "_sub": "GT · IT & Software", "cat": "IT & Software", "status": "Active", "rating": "4.5 (89)", "spend": "$31,200", "renewal": "Jan 22, 2026"}, {"name": "SecureLogix", "_sub": "SE · Security Services", "cat": "Security Services", "status": "Pending Review", "rating": "4.2 (56)", "spend": "$9,800", "renewal": "Nov 30, 2025"}, {"name": "Metro Packaging Ltd.", "_sub": "MP · Packaging & Logistics", "cat": "Packaging & Logistics", "status": "Active", "rating": "4.6 (104)", "spend": "$18,460", "renewal": "Feb 05, 2026"}, {"name": "BrightNest Cleaning", "_sub": "BN · Maintenance", "cat": "Maintenance", "status": "Inactive", "rating": "3.9 (42)", "spend": "$4,120", "renewal": "Expired · Oct 10, 2025"}], "previewRows": 5, "menu": [{"view": "dashboard", "label": "Dashboard"}, {"view": "module", "label": "Vendors"}, {"view": "module", "label": "Contracts"}, {"view": "module", "label": "Invoices"}, {"view": "module", "label": "Compliance"}, {"view": "module", "label": "Performance"}, {"view": "module", "label": "Payments"}, {"view": "module", "label": "Settings"}]};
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
