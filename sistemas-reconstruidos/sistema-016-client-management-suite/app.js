
const CFG = {"slug": "sistema-016-client-management-suite", "name": "Suíte de Gestão de Clientes", "entity": "Cliente", "columns": [{"key": "name", "label": "Cliente", "ph": "Nova Tech"}, {"key": "sector", "label": "Setor", "ph": "Tech"}, {"key": "stage", "label": "Etapa", "pill": true, "options": ["Novos Leads", "Contatados", "Qualificados", "Proposta", "Ganhos"]}, {"key": "value", "label": "Valor", "ph": "$12k"}, {"key": "contact", "label": "Contato", "ph": "Jamie Lee"}], "records": [{"name": "Nova Tech", "_sub": "Tech", "sector": "Tech", "stage": "Novos Leads", "value": "$12k", "contact": "Jamie Lee"}, {"name": "Orion Labs", "_sub": "Saúde", "sector": "Saúde", "stage": "Novos Leads", "value": "$8.5k", "contact": "Alex Chen"}, {"name": "Summit Co", "_sub": "Finanças", "sector": "Finanças", "stage": "Contatados", "value": "$22k", "contact": "Taylor"}, {"name": "Bluewave", "_sub": "Comércio Eletrônico", "sector": "Comércio Eletrônico", "stage": "Contatados", "value": "$15k", "contact": "Morgan"}, {"name": "Zenith Corp", "_sub": "SaaS", "sector": "SaaS", "stage": "Qualificados", "value": "$30k", "contact": "Jordan"}, {"name": "Cloudify", "_sub": "Cloud", "sector": "Cloud", "stage": "Qualificados", "value": "$18k", "contact": "Robin"}, {"name": "Vertex Inc", "_sub": "Indústria", "sector": "Indústria", "stage": "Proposta", "value": "$45k", "contact": "Sam"}, {"name": "Brightpath", "_sub": "Marketing", "sector": "Marketing", "stage": "Ganhos", "value": "$20k", "contact": "—"}], "previewRows": 8, "menu": [{"view": "dashboard", "label": "Painel"}, {"view": "module", "label": "Clientes"}, {"view": "module", "label": "Leads"}, {"view": "module", "label": "Faturas"}, {"view": "module", "label": "Contratos"}, {"view": "module", "label": "Suporte"}, {"view": "module", "label": "Análises"}, {"view": "module", "label": "Configurações"}]};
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
  if(/(ativo|pago|conclu|excelente|mitigado|no prazo|em estoque|100%)/.test(v)) return "green";
  if(/(licença|pendente|revisão|agendad|planejado|alto|crítico|estoque baixo)/.test(v)) return "amber";
  if(/(expirado|atrasado|inativo)/.test(v)) return "red";
  if(/(andamento|em rota)/.test(v)) return "blue"; return "gray"; }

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
