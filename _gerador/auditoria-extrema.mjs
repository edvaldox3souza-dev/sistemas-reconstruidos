// Auditoria extrema: fluxos além da homologação, nos 18 sistemas.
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
  const t = {sistema: slug, testes: 0, aprovados: 0, reprovados: []};
  const check = (name, cond) => { t.testes++; if (cond) t.aprovados++; else t.reprovados.push(name); };
  const page = await browser.newPage();
  await page.setViewport({width:1600, height:1050});
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  page.on('dialog', async d => { await d.accept(); });
  await page.goto('file://' + path.join(root,'sistemas-reconstruidos',slug,'index.html'), {waitUntil:'load'});
  await page.evaluate(() => localStorage.clear());
  await page.reload({waitUntil:'load'});

  // acessibilidade básica (WCAG): lang, título, labels, foco, contraste de texto presente
  const a11y = await page.evaluate(() => ({
    lang: document.documentElement.lang,
    title: document.title.length > 3,
    metaDesc: !!document.querySelector('meta[name="description"]'),
    inputsSemLabel: [...document.querySelectorAll('input:not([type="hidden"]):not([type="file"])')]
      .filter(i => !i.closest('label') && !i.getAttribute('aria-label') && !i.placeholder).length,
    botoesSemTexto: [...document.querySelectorAll('button')]
      .filter(b => !b.textContent.trim() && !b.getAttribute('aria-label')).length,
  }));
  check('lang pt-BR', a11y.lang === 'pt-BR');
  check('título presente', a11y.title);
  check('meta descrição presente', a11y.metaDesc);
  check('inputs com rótulo/placeholder', a11y.inputsSemLabel === 0);
  check('botões com texto ou aria-label', a11y.botoesSemTexto <= 2);

  // acessibilidade profunda + identificadores íntegros (ciclo 23/12/2026 3h:
  // tradutor já corrompeu id do filtro, data-k, chave de coluna e path SVG)
  const a11y2 = await page.evaluate(() => ({
    skip: !!document.querySelector('a.skip[href="#conteudo"]'),
    ariaCurrent: document.querySelectorAll('.nav-btn[aria-current="page"]').length,
    toastLive: document.querySelector('#toast')?.getAttribute('aria-live') === 'polite',
    modalRotulado: document.querySelector('.modal')?.getAttribute('aria-labelledby') === 'modalTitle',
    camposRotulados: [...document.querySelectorAll('#addForm input, #addForm select')]
      .every(i => i.id && document.querySelector('label[for="' + i.id + '"]')),
    thTeclado: [...document.querySelectorAll('th[data-k]')]
      .every(th => th.querySelector('button.th-btn') && th.hasAttribute('aria-sort')),
    filtroVivo: (() => { const sel = document.querySelector('#statusFilter');
      return !!sel && sel.options.length > 1; })(),
    colunasComDados: CFG.columns.every(c =>
      records.some(r => String(r[c.key] ?? '').trim() !== '')),
    svgIntegro: ![...document.querySelectorAll('path[d]')]
      .some(pth => /^M\d+\.\d+ L/.test(pth.getAttribute('d')) ||
                   /\d,\dh/.test(pth.getAttribute('d'))),
  }));
  check('link pular para o conteúdo', a11y2.skip);
  check('módulo atual anunciado (aria-current)', a11y2.ariaCurrent === 1);
  check('toast anunciado (aria-live)', a11y2.toastLive);
  check('modal rotulado (aria-labelledby)', a11y2.modalRotulado);
  check('campos do modal com label associado', a11y2.camposRotulados);
  check('ordenação por teclado (botão + aria-sort)', a11y2.thTeclado);
  check('filtro por status presente e populado', a11y2.filtroVivo);
  check('nenhuma coluna vazia por chave corrompida', a11y2.colunasComDados);
  check('paths SVG íntegros (sem tradução em código)', a11y2.svgIntegro);

  // cada módulo: abre, título muda, tabela renderiza, sem erro
  const navCount = await page.$$eval('.nav-btn', b => b.length);
  let modulosOk = true, titulos = new Set();
  for (let i = 1; i < navCount; i++) {
    await page.$$eval('.nav-btn', (bs, i) => bs[i].click(), i);
    const info = await page.evaluate(() => ({
      titulo: document.querySelector('#moduleTitle')?.textContent || '',
      linhas: document.querySelectorAll('#moduleRows tr').length,
      extra: document.querySelector('#moduleExtra')?.innerHTML.length || 0,
    }));
    titulos.add(info.titulo);
    if (!info.titulo || info.linhas < 1) modulosOk = false;
  }
  check('todos os módulos abrem com título e registros', modulosOk);
  check('títulos de módulo distintos', titulos.size >= navCount - 2);

  // Configurações e Relatórios funcionais
  const labels = await page.$$eval('.nav-btn', bs => bs.map(b => b.textContent.trim()));
  const idxCfg = labels.findIndex(l => /configura/i.test(l));
  const idxRel = labels.findIndex(l => /relat|an[aá]lis/i.test(l));
  if (idxCfg > 0) {
    await page.$$eval('.nav-btn', (bs, i) => bs[i].click(), idxCfg);
    const tem = await page.evaluate(() => document.querySelector('#moduleExtra')?.textContent.includes('Configurações do sistema'));
    check('módulo Configurações funcional', !!tem);
  }
  if (idxRel > 0) {
    await page.$$eval('.nav-btn', (bs, i) => bs[i].click(), idxRel);
    const tem = await page.evaluate(() => document.querySelector('#moduleExtra')?.textContent.includes('Resumo do relatório'));
    check('módulo Relatórios funcional', !!tem);
  }

  // busca sem resultado mostra vazio, não quebra
  await page.$$eval('.nav-btn', bs => bs[1].click());
  await page.evaluate(() => { const i = document.querySelector('#globalSearch');
    i.value = 'zzz-nao-existe-zzz'; i.dispatchEvent(new Event('input', {bubbles:true})); });
  const vazio = await page.evaluate(() => document.querySelector('#moduleRows')?.textContent.includes('Nenhum registro'));
  check('busca sem resultado mostra vazio', !!vazio);
  await page.evaluate(() => { const i = document.querySelector('#globalSearch');
    i.value = ''; i.dispatchEvent(new Event('input', {bubbles:true})); });

  // modal abre e fecha com Escape
  await page.evaluate(() => openModal());
  const modalAberto = await page.evaluate(() => document.querySelector('#modalBg').classList.contains('on') ||
    getComputedStyle(document.querySelector('#modalBg')).display !== 'none');
  await page.keyboard.press('Escape');
  check('modal abre', !!modalAberto);

  // excluir todos persiste vazio após reload (bug histórico)
  await page.evaluate(() => { records = []; save(); renderAll(); });
  await page.reload({waitUntil:'load'});
  const qtd = await page.evaluate(() => records.length);
  check('lista vazia persiste após reload', qtd === 0);
  await page.evaluate(() => restoreSeed());
  const qtd2 = await page.evaluate(() => records.length);
  check('restaurar dados da foto funciona', qtd2 > 0);

  // celular 390px sem rolagem horizontal em todos os módulos
  await page.setViewport({width:390, height:844});
  let semRolagem = true;
  for (let i = 0; i < navCount; i++) {
    await page.$$eval('.nav-btn', (bs, i) => bs[i].click(), i);
    const ok = await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1);
    if (!ok) semRolagem = false;
  }
  check('celular 390px sem rolagem horizontal em todos os módulos', semRolagem);

  // segurança (ciclo 23/12/2026 4h): CSP/referrer, XSS via cadastro,
  // anti-fórmula CSV, limite de importação, localStorage envenenado, cota
  const seg = await page.evaluate(() => ({
    csp: !!document.querySelector('meta[http-equiv="Content-Security-Policy"]'),
    referrer: document.querySelector('meta[name="referrer"]')?.content === 'no-referrer',
    csv: csvCell(' =2+5').startsWith('"\'') && csvCell('|calc').startsWith('"\'') &&
         csvCell('=2+5').startsWith('"\'') && csvCell('Texto normal') === '"Texto normal"',
  }));
  check('CSP e referrer presentes', seg.csp && seg.referrer);
  check('CSV anti-injeção de fórmula (espaço, |, =)', seg.csv);
  const xss = await page.evaluate(() => {
    const rec = {}; CFG.columns.forEach(c => rec[c.key] = '');
    rec[CFG.columns[0].key] = '<img src=x onerror="window.__xss=1">';
    records.unshift(rec); renderAll();
    const cell = document.querySelector('#mainRows td');
    return { executou: !!window.__xss, imgInjetada: !!document.querySelector('#mainRows img'),
             textoVisivel: cell.textContent.includes('<img') };
  });
  check('XSS via cadastro não executa nem injeta HTML', !xss.executou && !xss.imgInjetada && xss.textoVisivel);
  const imp = await page.evaluate(() => {
    const antes = records.length;
    importCSV({files: [{size: 3000000}], value: 'x'});
    return { intacto: records.length === antes,
             aviso: document.querySelector('#toast').textContent.includes('2 MB') };
  });
  check('importação CSV acima de 2 MB rejeitada com aviso', imp.intacto && imp.aviso);
  const cota = await page.evaluate(() => {
    const orig = localStorage.setItem.bind(localStorage);
    localStorage.setItem = () => { throw new Error('QuotaExceededError'); };
    const ok = save();
    localStorage.setItem = orig;
    return { retornouFalso: ok === false,
             aviso: document.querySelector('#toast').textContent.includes('Não foi possível salvar') };
  });
  check('falha ao salvar avisa em vez de estourar', cota.retornouFalso && cota.aviso);
  await page.evaluate(() => {
    const veneno = [null, 'x', 42, {[CFG.columns[0].key]: {a: 1}, lixo: 'y'}];
    localStorage.setItem(storeKey, JSON.stringify(veneno));
  });
  await page.reload({waitUntil: 'load'});
  const limpo = await page.evaluate(() => ({
    qtd: records.length,
    tipoTexto: typeof records[0]?.[CFG.columns[0].key] === 'string',
    semLixo: !('lixo' in (records[0] || {})),
  }));
  check('localStorage envenenado é sanitizado sem quebrar', limpo.qtd === 1 && limpo.tipoTexto && limpo.semLixo);
  await page.evaluate(() => restoreSeed());

  // responsivo + performance (ciclo 23/12/2026 5h): itens de grid forçavam
  // rolagem horizontal em 17/18 sistemas (600–1024px; 016 até em 1280px) e
  // a importação validava duplicado varrendo todos os registros por linha.
  let semEstouro = true;
  for (const w of [320, 600, 768, 1024, 1280]) {
    await page.setViewport({width: w, height: 800});
    await page.evaluate(() => document.querySelectorAll('.nav-btn')[0]?.click());
    await new Promise(r => setTimeout(r, 60));
    semEstouro &&= await page.evaluate(() =>
      document.documentElement.scrollWidth <= innerWidth + 1);
    await page.evaluate(() => document.querySelectorAll('.nav-btn')[1]?.click());
    await new Promise(r => setTimeout(r, 60));
    semEstouro &&= await page.evaluate(() =>
      document.documentElement.scrollWidth <= innerWidth + 1);
  }
  check('sem rolagem horizontal em 320/600/768/1024/1280 (painel e módulo)', semEstouro);
  await page.setViewport({width: 1600, height: 1050});
  const lote = await page.evaluate(async () => {
    const base = structuredClone(CFG.records[0]);
    const k = CFG.columns[0].key;
    records = Array.from({length: 5000}, (_, i) =>
      ({...base, [k]: 'Existente ' + String(i).padStart(5, '0')}));
    const head = CFG.columns.map(c => c.label).join(';');
    const linhas = Array.from({length: 4998}, (_, i) =>
      'Novo ' + String(i).padStart(5, '0') + ';'.repeat(CFG.columns.length - 1));
    linhas.push('Existente 00001' + ';'.repeat(CFG.columns.length - 1)); // dup do banco
    linhas.push('Novo 00002' + ';'.repeat(CFG.columns.length - 1));      // dup no arquivo
    const texto = head + '\n' + linhas.join('\n');
    const t0 = performance.now();
    importCSV({files: [{size: texto.length, text: async () => texto}], value: 'x'});
    await new Promise(r => setTimeout(r, 50));
    while (records.length < 9998 && performance.now() - t0 < 8000)
      await new Promise(r => setTimeout(r, 50));
    return {ms: Math.round(performance.now() - t0), total: records.length,
            aviso: document.querySelector('#toast').textContent};
  });
  check('importação de ~5.000 sobre 5.000 rápida e sem duplicados',
    lote.total === 9998 && lote.ms < 1000 && lote.aviso.includes('4998 adicionado(s), 2 ignorado(s)'));
  await page.evaluate(() => { localStorage.clear(); restoreSeed(); });

  // módulos/fluxos (ciclo 23/12/2026 6h): busca sem acento achava 0,
  // nome interno de chave casava com tudo, moeda/data ordenavam como
  // texto e o painel Configurações ficava com a contagem antiga.
  const fluxo = await page.evaluate(() => {
    const inp = document.querySelector('#globalSearch');
    const busca = q => { inp.value = q;
      inp.dispatchEvent(new Event('input', {bubbles: true})); return filtered().length; };
    const rec = {...records[0], [CFG.columns[0].key]: 'Licença de Teste'};
    records.unshift(rec); renderAll();
    const semAcento = busca('licenca');
    records.splice(0, 1); save(); renderAll();
    const chave = CFG.columns[1].key;
    const casouChave = busca(chave);
    const valoresTem = records.filter(r =>
      Object.values(r).join(' ').toLowerCase().includes(chave.toLowerCase())).length;
    busca('');
    const ordena = compareValues('R$ 9.800', 'R$ 28.900') < 0 &&
      compareValues('-R$ 22.000', '-R$ 5.500') < 0 &&
      compareValues('R$ 8,5 mil', 'R$ 12 mil') < 0 &&
      compareValues('R$ 24,99', 'R$ 45,00') < 0 &&
      compareValues('20 de nov. de 2023', '12 de jan. de 2024') < 0 &&
      compareValues('03/02/2024', '12/01/2024') > 0;
    const labels = [...document.querySelectorAll('.nav-btn')].map(b => b.textContent.trim());
    const idxCfg = labels.findIndex(l => /configura/i.test(l));
    let painel = false;
    if (idxCfg > 0) {
      document.querySelectorAll('.nav-btn')[idxCfg].click();
      clearRecords();
      const zerado = document.querySelector('#moduleExtra').textContent.includes('0 registro(s)');
      restoreSeed();
      const voltou = document.querySelector('#moduleExtra').textContent
        .includes(records.length + ' registro(s)');
      painel = zerado && voltou;
    }
    return {semAcento, casouChave, valoresTem, ordena, painel};
  });
  check('busca sem acento acha registro com acento', fluxo.semAcento >= 1);
  check('busca não casa nome interno de chave', fluxo.casouChave === fluxo.valoresTem);
  check('ordenação de moeda/data PT-BR por valor real', fluxo.ordena);
  check('painel Configurações acompanha excluir/restaurar', fluxo.painel);

  check('zero erros de JS em toda a auditoria', errors.length === 0);
  results.push(t);
  console.log(slug, JSON.stringify(t));
  await page.close();
}
await browser.close();
const total = results.reduce((a, r) => a + r.testes, 0);
const ok = results.reduce((a, r) => a + r.aprovados, 0);
console.log('TOTAL', JSON.stringify({testes: total, aprovados: ok}), 'sistemas', results.length);
fs.writeFileSync(path.join(here, 'auditoria-extrema-resultado.json'), JSON.stringify(results, null, 2));
