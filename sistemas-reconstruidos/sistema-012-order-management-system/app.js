
const CFG = {"slug": "sistema-012-order-management-system", "name": "Sistema de Gestão de Pedidos", "entity": "Pedido", "columns": [{"key": "name", "label": "Nº do Pedido", "ph": "#ORD-10284"}, {"key": "customer", "label": "Cliente", "ph": "Cliente"}, {"key": "product", "label": "Produto", "ph": "Produto"}, {"key": "status", "label": "Status", "pill": true, "options": ["Entregue", "Processando", "Enviado", "Devolvido"]}, {"key": "amount", "label": "Valor", "ph": "$199.00"}, {"key": "date", "label": "Data", "ph": "8 de out. de 2024"}], "records": [{"name": "#ORD-10284", "_sub": "Emma Rodriguez", "customer": "Emma Rodriguez", "product": "Fones Sem Fio", "status": "Entregue", "amount": "$199.00", "date": "8 de out. de 2024"}, {"name": "#ORD-10283", "_sub": "Liam Chen", "customer": "Liam Chen", "product": "Relógio Inteligente Pro", "status": "Processando", "amount": "$329.00", "date": "8 de out. de 2024"}, {"name": "#ORD-10282", "_sub": "Noah Patel", "customer": "Noah Patel", "product": "Teclado Gamer", "status": "Enviado", "amount": "$89.50", "date": "7 de out. de 2024"}, {"name": "#ORD-10281", "_sub": "Olivia Kim", "customer": "Olivia Kim", "product": "USB-C Hub", "status": "Entregue", "amount": "$45.00", "date": "7 de out. de 2024"}, {"name": "#ORD-10280", "_sub": "James Wilson", "customer": "James Wilson", "product": "Capa para MacBook", "status": "Devolvido", "amount": "$29.99", "date": "6 de out. de 2024"}, {"name": "#ORD-10279", "_sub": "Sophia Martinez", "customer": "Sophia Martinez", "product": "Carregador de Celular", "status": "Entregue", "amount": "$24.99", "date": "6 de out. de 2024"}], "previewRows": 6, "menu": [{"view": "dashboard", "label": "Painel"}, {"view": "module", "label": "Pedidos"}, {"view": "module", "label": "Clientes"}, {"view": "module", "label": "Produtos"}, {"view": "module", "label": "Pagamentos"}, {"view": "module", "label": "Envios"}, {"view": "module", "label": "Devoluções"}, {"view": "module", "label": "Configurações"}]};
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
