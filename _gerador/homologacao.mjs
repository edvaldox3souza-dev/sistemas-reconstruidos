// Homologação E2E dos 18 sistemas — puppeteer-core + chrome-headless-shell local.
// Cada sistema: carregar, navegar todos os módulos, buscar, filtrar, ordenar,
// cadastrar (válido/duplicado/vazio/XSS), editar, excluir, exportar, importar,
// paginar, persistir após reload, restaurar. Saída: JSON com contagens reais.
import puppeteer from 'puppeteer-core';
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, '..');
const exe = fs.readdirSync(path.join(here, 'chrome-headless-shell'), {recursive:true})
  .find(f => String(f).endsWith('chrome-headless-shell'));
const slugs = fs.readdirSync(path.join(root, 'sistemas-reconstruidos')).sort();
const browser = await puppeteer.launch({executablePath: path.join(here,'chrome-headless-shell',exe),
  args:['--no-sandbox','--disable-gpu']});
const results = [];
for (const slug of slugs) {
  const t = {sistema: slug, testes: 0, aprovados: 0, reprovados: [], modulos: 0, ms: 0};
  const check = (name, cond) => { t.testes++; if (cond) t.aprovados++; else t.reprovados.push(name); };
  const page = await browser.newPage();
  await page.setViewport({width:1600, height:1050});
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  page.on('dialog', async d => { await d.accept(); });
  const t0 = Date.now();
  await page.goto('file://' + path.join(root,'sistemas-reconstruidos',slug,'index.html'), {waitUntil:'load'});
  t.ms = Date.now() - t0;
  await page.evaluate(() => localStorage.clear());
  await page.reload({waitUntil:'load'});
  check('carrega sem erro de JS', errors.length === 0);
  const rows0 = await page.$$eval('#mainRows tr', r => r.length);
  check('tabela inicial renderiza', rows0 >= 1);
  const navCount = await page.$$eval('.nav-btn', b => b.length);
  t.modulos = navCount;
  // navegar todos os módulos
  let navOk = true;
  for (let i = 1; i < navCount; i++) {
    await page.$$eval('.nav-btn', (bs, i) => bs[i].click(), i);
    const on = await page.$eval('#view-module', v => v.classList.contains('on'));
    if (!on) navOk = false;
  }
  check('navega todos os ' + (navCount-1) + ' módulos', navOk);
  await page.$$eval('.nav-btn', bs => bs[0].click());
  // busca
  const firstName = await page.$eval('#mainRows tr td b', b => b.textContent);
  await page.type('#globalSearch', firstName);
  const rowsQ = await page.$$eval('#mainRows tr', r => r.length);
  check('busca filtra', rowsQ >= 1 && rowsQ <= rows0);
  await page.$eval('#globalSearch', el => { el.value=''; el.dispatchEvent(new Event('input',{bubbles:true})); });
  // filtro por status (se existir)
  const hasFilter = await page.evaluate(() => {
    const sel = document.querySelector('#statusFilter');
    return sel && sel.style.display !== 'none' && sel.options.length > 1; });
  if (hasFilter) {
    await page.$$eval('.nav-btn', bs => bs[1].click());
    const val = await page.$eval('#statusFilter', s => s.options[1].value);
    await page.select('#statusFilter', val);
    const okF = await page.$$eval('#moduleRows tr', (rs, v) =>
      rs.every(r => r.textContent.includes(v) || r.textContent.includes('Nenhum')), val);
    check('filtro por status', okF);
    await page.select('#statusFilter', '');
    await page.$$eval('.nav-btn', bs => bs[0].click());
  }
  // ordenação
  await page.$$eval('.nav-btn', bs => bs[1].click());
  await page.$eval('th[data-k]', th => th.click());
  const sorted1 = await page.$$eval('#moduleRows tr td:first-child b', bs => bs.map(b => b.textContent));
  const asc = [...sorted1].sort((a,b)=>a.localeCompare(b,'pt-BR',{numeric:true}));
  check('ordenação crescente', JSON.stringify(sorted1) === JSON.stringify(asc));
  await page.$eval('th[data-k]', th => th.click());
  const sorted2 = await page.$$eval('#moduleRows tr td:first-child b', bs => bs.map(b => b.textContent));
  check('ordenação decrescente (2º clique)', JSON.stringify(sorted2) === JSON.stringify([...asc].reverse()));
  await page.$eval('th[data-k]', th => th.click());
  // cadastro vazio (negativo)
  const before = await page.evaluate(() => JSON.parse(localStorage.getItem(Object.keys(localStorage).find(k=>k.startsWith('recon-')))||'[]').length || document.querySelectorAll('#moduleRows tr').length);
  await page.evaluate(() => openModal());
  await page.$eval('#addForm', f => f.requestSubmit());
  const toastEmpty = await page.$eval('#toast', t => t.textContent);
  check('cadastro vazio rejeitado', /Preencha/.test(toastEmpty));
  // cadastro válido
  await page.type('#f0', 'Teste Homologação');
  await page.$eval('#addForm', f => f.requestSubmit());
  const hasNew = await page.evaluate(() => document.body.textContent.includes('Teste Homologação'));
  check('cadastro válido aparece', hasNew);
  // duplicado (negativo)
  await page.evaluate(() => openModal());
  await page.type('#f0', 'Teste Homologação');
  await page.$eval('#addForm', f => f.requestSubmit());
  const toastDup = await page.$eval('#toast', t => t.textContent);
  check('duplicado rejeitado', /Já existe/.test(toastDup));
  await page.evaluate(() => closeModal());
  // XSS (negativo de segurança)
  await page.evaluate(() => openModal());
  await page.type('#f0', '<img src=x onerror="window.__xss=1">');
  await page.$eval('#addForm', f => f.requestSubmit());
  const xss = await page.evaluate(() => window.__xss === 1);
  check('XSS neutralizado (escape)', !xss);
  // edição
  await page.evaluate(() => { const i = records.findIndex(r => Object.values(r).includes('Teste Homologação')); editRecord(i); });
  await page.$eval('#f0', el => { el.value = 'Teste Editado'; });
  await page.$eval('#addForm', f => f.requestSubmit());
  check('edição atualiza', await page.evaluate(() => document.body.textContent.includes('Teste Editado')));
  // persistência após reload
  await page.reload({waitUntil:'load'});
  check('persiste após reload', await page.evaluate(() => document.body.textContent.includes('Teste Editado')));
  // exportação (conteúdo real via função)
  const csvOk = await page.evaluate(() => {
    let captured = null;
    const orig = URL.createObjectURL;
    URL.createObjectURL = b => { captured = b; return 'blob:fake'; };
    exportCSV(); URL.createObjectURL = orig;
    return captured ? captured.text().then(t => t.includes('Teste Editado') && t.includes(';')) : false; });
  check('exporta CSV com dados reais', csvOk === true);
  // importação
  const tmpCsv = path.join(here, 'import-teste.csv');
  const header = await page.evaluate(() => CFG.columns.map(c => c.label).join(';'));
  const cols = await page.evaluate(() => CFG.columns.length);
  fs.writeFileSync(tmpCsv, header + '\n' + ['Importado Homologação', ...Array(cols-1).fill('')].join(';') + '\n');
  await page.$$eval('.nav-btn', bs => bs[1].click());
  const fileInput = await page.$('input[type=file]');
  await fileInput.uploadFile(tmpCsv);
  await new Promise(r => setTimeout(r, 600));
  check('importa CSV', await page.evaluate(() => records.some(r => Object.values(r).includes('Importado Homologação'))));
  // paginação: força >8 registros via importação em massa
  const many = header + '\n' + Array.from({length:12}, (_,i) =>
    ['Pagina Teste ' + String(i).padStart(2,'0'), ...Array(cols-1).fill('')].join(';')).join('\n') + '\n';
  fs.writeFileSync(tmpCsv, many);
  await fileInput.uploadFile(tmpCsv);
  await new Promise(r => setTimeout(r, 600));
  const pageInfo = await page.$eval('#pageInfo', e => e.textContent);
  const nextEnabled = await page.$eval('#pageNext', b => !b.disabled);
  check('paginação ativa (' + pageInfo + ')', nextEnabled && /de [2-9]/.test(pageInfo));
  await page.$eval('#pageNext', b => b.click());
  check('avança página', /Página 2/.test(await page.$eval('#pageInfo', e => e.textContent)));
  // exclusão
  const countBefore = await page.evaluate(() => records.length);
  await page.evaluate(() => { const i = records.findIndex(r => Object.values(r).includes('Teste Editado')); delRecord(i); });
  const countAfter = await page.evaluate(() => records.length);
  check('exclusão remove do armazenamento', countAfter === countBefore - 1);
  // restaurar dados da foto
  await page.evaluate(() => restoreSeed());
  check('restaura dados originais', await page.evaluate(() =>
    !document.body.textContent.includes('Importado Homologação')));
  // responsivo
  await page.setViewport({width:390, height:844});
  await page.reload({waitUntil:'load'});
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth <= 420);
  check('responsivo 390px sem rolagem horizontal', overflow);
  check('sem erros de JS no fluxo todo', errors.length === 0);
  if (errors.length) t.reprovados.push('erros JS: ' + errors.slice(0,2).join(' | '));
  results.push(t);
  console.log(slug, JSON.stringify(t));
  await page.close();
}
await browser.close();
fs.writeFileSync(path.join(here,'homologacao-resultado.json'), JSON.stringify(results, null, 2));
const tot = results.reduce((a,r)=>({testes:a.testes+r.testes, aprovados:a.aprovados+r.aprovados}), {testes:0,aprovados:0});
console.log('TOTAL', JSON.stringify(tot), 'sistemas', results.length);
