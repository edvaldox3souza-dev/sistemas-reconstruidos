# Auditoria Extrema — Módulos, Submódulos e Fluxos (22/12/2026)

Find-skills acionada: wcag-audit-patterns (14,1K instalações) e code-review
(mattpocock, 1M) instaladas após auditoria (Safe, 0 alertas), com regras do
dono por cima. Suíte extrema própria (_gerador/auditoria-extrema.mjs),
além da homologação: acessibilidade (lang, título, meta, rótulos, botões),
cada módulo abre com título distinto e registros, Configurações e
Relatórios funcionais, busca sem resultado, modal, lista vazia persistindo
após reload, restauração, celular 390px sem rolagem horizontal em todos os
módulos, zero erros de JS.

Primeira rodada: 264/265 — falha real encontrada (campos do editor do CMS
017 sem rótulo de acessibilidade), corrigida na base do gerador.
Rodada final: **265/265** na auditoria extrema + **360/360** na homologação.
Total: 625 verificações automatizadas aprovadas nos 18 sistemas.
Não verificado por automação: leitura de tela real e contraste medido por
ferramenta externa — registrado sem inventar.

## Ciclo noturno 23/12/2026 — 1h (foco: textos e traduções)

Varredura de resíduos em inglês e corrupções nos 18 sistemas (HTML + app.js).
Falhas reais encontradas e corrigidas na base (_gerador/traducao.py):
- Corrupções por retradução dentro de palavra já traduzida: "Progressoo"
  (010, 013) e "concluídod" (013). Causa: substituição por substring sem
  trava. Correção na base: traduzir() não substitui quando o termo é seguido
  de letra minúscula (protege também "Cloudify" de virar "Nuvemify").
- Subtítulos "Welcome back, Spencer…" sem traduzir (003, 011, 015): a frase
  do dicionário não casava com o apóstrofo escapado (&#x27;) da página.
- "Search ativos…" (014), "Last updated hoje at 09:42 AM" (014),
  "· Export" (012), "74/54 tasks" e "3/5 tasks" (013, 015),
  "1 semana ago" (007), horários com AM (014, 018), eixos de gráfico
  "Jul"/"Aug" sem traduzir (003, 014) e 3 rótulos de eixo vazios no gráfico
  do 018 (preenchidos jul./out./nov. pela sequência mensal abr.–nov.).
- Nomes visíveis traduzidos: Admin→Administrador, System Online, Warehouse B,
  Site North, Mechanical Keyboard, USB-C Cable, Laptop, Monitor 4K Display,
  cursos do 010, arquivos do 007, Produto Launch/Update July, Cloud→Nuvem.
- Tentativa descartada com prova: " ago" genérico quebrava "20 de ago. de
  2025"; ficou só o caso específico "semana ago".
Find-skills consultada (i18n localization): melhores opções abaixo de 1K
instalações e voltadas a framework i18next — nenhuma instalada (não útil
para o dicionário estático do gerador; auditoria registrada).
Regenerado e conferido por diff palavra a palavra. Suítes após a correção:
**360/360** homologação + **265/265** auditoria extrema.
Pendente para ciclo de dados/CSV: valores monetários ainda em formato
US$ (ex.: $3,240) e milhares com vírgula (1,248) — decisão de formato
PT-BR (R$ 3.240) a aplicar com cuidado para não quebrar CSV.

## Ciclo noturno 23/12/2026 — 2h (foco: dados, CSV e formato numérico PT-BR)

Pendência do ciclo das 1h fechada: valores monetários e números agora em
formato PT-BR nos 18 sistemas, corrigido na base (_gerador/traducao.py,
_localizar_numeros): $84,200→R$ 84.200, $199.00→R$ 199,00, $12.4k→R$ 12,4 mil,
$248k→R$ 248 mil, 1,248→1.248, 1,240L→1.240L, +12.4%→+12,4%, 34.2k→34,2 mil,
34.2 GB→34,2 GB, 14.5h→14,5h, avaliação 4.8 (132)→4,8 (132). Padrões
cirúrgicos com prova caso a caso: SVG (stroke-width="1.8", paths), versões
(v2.4.1, v3.0) e rgba(120,140,180,.25) intactos. Resíduos achados na
varredura: "Pico: $15,920 on 8 de out."→"em 8 de out." e "A-01 to A-08"/
"B-01 to B-08"→"a". Pós-regeneração: zero ocorrências de "$<dígito>" e de
percentual com ponto decimal em HTML+app.js dos 18.

Falhas reais de CSV corrigidas na base (_gerador/gerar.py, template dos 18):
- parseCSV tratava ";" e "," como separadores ao mesmo tempo: um CSV PT-BR
  sem aspas com valor "R$ 3.240,50" quebrava em duas colunas. Agora o
  separador é detectado pelo cabeçalho (";" vence; "," continua aceito).
- Roundtrip exportar→importar corrompia valores com sinal: o apóstrofo
  anti-fórmula do exportCSV ('+R$ 1.200) voltava gravado no registro.
  A importação agora remove esse apóstrofo quando seguido de = + - @.
Parser testado isolado (extraído do app.js gerado): decimal com vírgula sem
aspas, célula entre aspas com ";", CSV com vírgula, CRLF — 5/5 corretos.

Find-skills consultada ("csv data import export"): melhores opções abaixo de
200 instalações e de nicho (instrumentos, CRM, Apple) — nenhuma instalada.
Suítes após a correção: **360/360** homologação + **265/265** auditoria extrema.

## Ciclo noturno 23/12/2026 — 3h (foco: acessibilidade WCAG)

Falha grave encontrada na inspeção e corrigida na base: o tradutor era
aplicado à página inteira como texto puro e corrompia código —
`id="statusFilter"` virava `id="statusFiltrar"` (filtro por status morto
nos 18; o teste da homologação era condicional e pulava em silêncio),
`data-k` e a chave da coluna no CFG eram traduzidos (ex.: "due"→"a vencer",
coluna Prazo vazia no 002 e equivalentes em 6 sistemas) e paths SVG eram
alterados pela localização numérica (`M34,136`→`M34.136`, `17.3h`→`17,3h`,
39 paths). Correção na base: `traduzir_html()` traduz só nós de texto e
atributos de texto (placeholder/title/aria-label/alt/content), nunca
id/class/onclick/data-k/style/path; `traduzir_obj()` protege as chaves de
código do CFG (key/slug/view); `go()` lê o rótulo do botão em vez de
recebê-lo no onclick. Resíduo "Depreciation" no menu do 014 traduzido.

Acessibilidade (wcag-audit-patterns já instalada; find-skills consultada —
opções fortes, mas sobrepostas à instalada, nenhuma nova instalada):
link "Pular para o conteúdo", nav com aria-label, aria-current no módulo
ativo, busca e botões de ícone com aria-label, labels associados (for/id)
nos 91 campos de modal, ordenação por teclado (botão no th + aria-sort),
Importar CSV como botão focável (antes label com input oculto, inalcançável
por teclado), modal aria-labelledby com foco preso (Tab circula) e retorno
do foco ao fechar, toast role=status/aria-live, botões editar/excluir com
nome do registro, gráficos role=img com aria-label, prefers-reduced-motion
respeitado (CSS + rolagem), alvos de toque ≥34px e contraste das pills/setas
por tema (medido: azul no escuro 2,75→5,59; seta verde no claro 2,05→4,51;
verde no escuro 4,31→8,16 — fundo representativo, vidro translúcido varia).

Suíte extrema ganhou 9 verificações/sistema (skip, aria-current, live,
modal rotulado, labels, teclado/aria-sort, filtro vivo, nenhuma coluna
vazia, SVG íntegro) e a homologação passou a executar de verdade o teste
de filtro (+1/sistema). Resultado real: **378/378** homologação +
**427/427** auditoria extrema = 805 verificações.
Não verificado: leitor de tela real (NVDA/JAWS/VoiceOver) — sem inventar.

## Ciclo noturno 23/12/2026 — 4h (foco: segurança)

Revisão pela secure-code-review já instalada (find-skills consultada:
"web security xss" trouxe pentest pesado e OWASP web-security-review 1,6K,
sobreposta à instalada — nenhuma nova instalada). Superfície: sem servidor,
sem recursos externos, sem segredos no código (varredura limpa); entrada não
confiável = formulário, CSV importado e localStorage. XSS já estava coberto
(esc() em toda renderização, toast via textContent, onclick só com índice
numérico) — confirmado por teste com payload `<img onerror>` nos 18.

Falhas reais provadas antes da correção e corrigidas na base
(_gerador/gerar.py, template dos 18):
- localStorage envenenado quebrava tudo: array com null/texto/número
  derrubava a renderização e objeto em campo derrubava a validação.
  Agora load() sanitiza: só objetos simples, só chaves conhecidas
  (colunas + _sub/_barSub), valores sempre texto (teto 2.000 caracteres).
- save() sem proteção: cota cheia/bloqueio estourava exceção e a tela
  dizia "salvo" sem ter salvo. Agora retorna sucesso/falha, avisa com
  orientação de exportar CSV e os fluxos (salvar, excluir, importar,
  restaurar, limpar) só confirmam sucesso se gravou de verdade.
- Anti-injeção de fórmula no CSV tinha brecha: " =2+5" (espaço antes) e
  "|calc" passavam sem o apóstrofo. Padrão reforçado (espaços + = + - @ | %)
  e a reimportação remove o apóstrofo nos mesmos casos (roundtrip íntegro).
- Contagem por status sumia com valor "__proto__" (objeto comum). Trocado
  por Object.create(null) nas estatísticas e nos relatórios.
- Importação CSV sem limites: arquivo gigante travava a aba e estourava o
  armazenamento. Limites com aviso claro: 2 MB e 5.000 registros por vez,
  célula com teto de 2.000 caracteres; campos do modal com maxlength 500.
- Cabeçalhos: CSP via meta (default-src 'self', object-src/base-uri 'none',
  connect-src 'self' — sem exfiltração externa; 'unsafe-inline' segue
  necessário pelos onclick do template, registrado sem maquiar) e
  referrer no-referrer nos 18. Abertura local (file://) conferida nas suítes.

Suíte extrema ganhou 6 verificações de segurança/sistema (CSP/referrer,
anti-fórmula, XSS, limite de importação, falha ao salvar, localStorage
envenenado). Resultado real: **378/378** homologação + **535/535** auditoria
extrema = 913 verificações.
Não verificado: comportamento do Excel/LibreOffice real diante das células
neutralizadas (só a regra de prefixo foi testada) e CSP no GitHub Pages ao
vivo (conferência das URLs fica para a bateria final das 7h).

## Ciclo noturno 23/12/2026 — 5h (foco: performance e responsivo)

Medição local (Chrome headless, file://): 3 requisições por sistema
(HTML+CSS+JS, zero recursos externos), FCP/LCP entre 284–508 ms, CLS
máximo 0,028, TBT ~0; com CPU 4× mais lenta, FCP 624 ms no sistema 001.
Ao vivo no GitHub Pages: gzip ativo (portal 1,4 KB; sistema 001:
HTML 4,3 KB + CSS 4,7 KB + JS 6,4 KB), Cache-Control max-age=600
(padrão do Pages, não configurável). Tempos de rede medidos daqui
passam pelo proxy — não representam o aparelho do usuário.
Find-skills consultada ("responsive design"): a mais instalada
(wshobson/agents, 24,7K) já está instalada e aplicada — nenhuma nova.

Falhas reais provadas antes da correção e corrigidas na base
(_gerador/gerar.py):
- Rolagem horizontal em 17 dos 18 sistemas em alguma largura entre
  600–1024px, e o 016 estourava até em 1280px (página com 1609px).
  Causa: itens de grid com min-width automático forçavam a largura do
  conteúdo (main sem coluna definida, topbar/busca/títulos travando).
  Correção: colunas 1fr viram minmax(0,1fr), filhos de grid podem
  encolher, busca e títulos sem largura mínima travada. A tabela larga
  dentro do contêiner com rolagem própria é intencional, não defeito.
- Sistema 014 em 320px: file-grid com estilo inline de 2 colunas
  ignorava a media query de celular (página com 338px). Virou classe
  .duas no CSS, que a media query de 560px consegue sobrepor.
- Importação CSV O(n²): validar duplicado varria todos os registros
  por linha importada — 5.000 linhas sobre 5.000 registros levavam
  ~1,7s só de validação no desktop (vários segundos no celular).
  Agora a importação monta um conjunto de valores existentes uma vez
  (duplicado no banco e duplicado dentro do arquivo seguem rejeitados).

Suíte extrema ganhou 2 verificações/sistema (sem rolagem horizontal em
320/600/768/1024/1280 no painel e no módulo; importação de ~5.000
sobre 5.000 rápida e sem duplicados). Resultado real: **378/378**
homologação + **571/571** auditoria extrema = 949 verificações.
Não verificado: Core Web Vitals de campo (usuários reais) e aparelho
físico — medição é de laboratório local, registrada sem inventar.

## Ciclo noturno 23/12/2026 — 6h (foco: módulos/fluxos + portal; fechamento)

Find-skills consultada ("search ux sorting"): opções de nicho com baixa
instalação (203/43/33) e uma genérica sobreposta às já aplicadas — nenhuma
nova instalada. Sonda própria nos 18 + portal provou as falhas antes da
correção; todas corrigidas na base (_gerador/gerar.py, template dos 18;
portal index.html, que não é gerado pelo gerar.py):

- Busca sem acento achava 0: "licenca" não encontrava "Licença" (17/18
  testáveis; o 011 não tinha acento nos dados da foto). Agora a busca
  normaliza acento/caixa dos dois lados (norm()).
- Busca casava nome interno de chave: filtered() usava JSON.stringify(r),
  então buscar "dept"/"status"/"owner" retornava todos os registros.
  Agora só valores visíveis (colunas + _sub/_barSub) entram na busca.
- Ordenação de moeda/data como texto: "R$ 9.800" vinha depois de
  "R$ 28.900" (014), "-R$ 22.000" depois de "-R$ 5.500" (003) e data
  "12 de jan. de 2024" não ordenava. Novo compareValues()/sortValue()
  converte moeda PT-BR (milhares, decimal, "mil"/"mi", negativo),
  percentual, número e data ("12 de jan. de 2024" e dd/mm/aaaa);
  vazio sempre por último, nos dois sentidos.
- Painel Configurações/Relatórios com contagem velha: após "Excluir
  todos" ou restaurar, o painel seguia mostrando o total antigo (18/18).
  renderAll() agora regenera o painel do módulo atual, preservando o
  foco no botão clicado.
- Portal (19ª URL): sem meta descrição e com rolagem horizontal de 2px
  em 320px (grade minmax(300px,1fr) + padding). Meta descrição e
  referrer adicionados; grade virou minmax(min(300px,100%),1fr).
  Conferido em 320/390/768/1280: sem rolagem, 18 links, lang pt-BR.

Suíte extrema ganhou 4 verificações/sistema (busca sem acento, busca não
casa chave interna, ordenação moeda/data por valor real, painel acompanha
excluir/restaurar). Resultado real: **378/378** homologação +
**643/643** auditoria extrema = 1.021 verificações.
Repo deixado limpo e commitado para a bateria final das 7h.
Não verificado neste ciclo: conferência ao vivo das 19 URLs (fica para a
bateria final das 7h) e semelhança visual foto×sistema por pixel (teto
honesto ~50,5% na área da interface, sem promessa de idêntico/90%).

## Bateria final — 23/12/2026, 7h (encerramento da noite)

Repo conferido limpo antes da bateria (main sincronizada com origin/main,
último commit do ciclo das 6h: 3947fbd). Bateria completa executada de
novo nesta hora, sem reaproveitar resultado de ciclo anterior:

- Auditoria extrema: **643/643** (18 sistemas, zero reprovados).
- Homologação: **378/378** (18 sistemas, zero reprovados, 8 módulos cada).
- Total: **1.021 verificações automatizadas aprovadas**. No início da
  noite eram 625 (360 + 265); as suítes cresceram 396 verificações porque
  cada falha real encontrada virou teste permanente.
- Ao vivo no GitHub Pages: as **19 URLs** (portal + 18 sistemas) responderam
  **200**, todas com `lang="pt-BR"`, meta descrição e título em PT-BR, e
  nenhuma corrupção da lista vigiada (Progressoo, concluídod, Alertaas,
  statusFiltrar, "Welcome back", "Search ativos", "Last updated",
  "1 semana ago", "tasks", TikTok, Depreciation, "System Online",
  "Warehouse B", "Mechanical Keyboard"). Conferência extra: os 18 app.js
  e os 18 styles.css ao vivo também responderam 200, sem essas corrupções,
  e o HTML/CSS/JS ao vivo é **idêntico byte a byte** ao arquivo local
  commitado (hash SHA-256 comparado) — o que está no ar é o que foi
  testado. Última modificação no Pages: 23/12/2026 06:03 (horário de
  Brasília), correspondente ao ciclo das 6h.
- CSP presente nos 18 sistemas; referrer no-referrer nas 19 páginas.

Resumo da noite (6 ciclos, 6 commits, 63 arquivos alterados desde o
go-live, +4.064/−1.001 linhas): 1h textos/traduções (corrupções e resíduos
em inglês corrigidos na base); 2h dados/CSV e formato numérico PT-BR;
3h acessibilidade WCAG e o conserto grave do tradutor que corrompia
código (filtro por status morto, colunas vazias, paths SVG alterados);
4h segurança (localStorage sanitizado, falha ao salvar avisada,
anti-fórmula CSV reforçado, limites de importação, CSP/referrer);
5h performance e responsivo (rolagem horizontal em 17/18 corrigida,
importação CSV O(n)); 6h módulos/fluxos (busca sem acento e só em valores
visíveis, ordenação de moeda/data por valor real, painel Configurações
atualizando, portal com meta descrição e sem rolagem em 320px).
A find-skills foi consultada em todos os ciclos; nenhuma skill nova foi
instalada durante a noite — as candidatas eram de nicho, pouco instaladas
ou sobrepostas às já instaladas e aplicadas.

Não verificado, sem inventar: leitor de tela real (NVDA/JAWS/VoiceOver),
aparelho físico, Core Web Vitals de campo (usuários reais), comportamento
do Excel/LibreOffice real diante das células CSV neutralizadas, e
login/sincronização entre aparelhos (dependem da escolha de hospedagem
do backend por Leandro; hoje os dados vivem no navegador de quem abre).
Semelhança visual foto×sistema por pixel segue no teto honesto de
~50,5% na área da interface pelas regras do dono (PT-BR, sem marca
d'água/TikTok, sistema funcional de verdade) — sem promessa de
idêntico/90%. Sem promessa de ausência absoluta de defeitos: o que foi
provado é o que está acima, com as suítes no repo para repetir.

## Verificação systematic-debugging (23/12/2026, manhã)

Skill systematic-debugging instalada a pedido do dono (obra/superpowers,
387K instalações, auditoria Safe/0 alertas, original preservado + regras
dele). Método aplicado aos 18: investigar antes de corrigir — nenhuma
falha reproduzida, nenhuma correção necessária. Suítes rerodadas:
homologação 378/378 + auditoria extrema 643/643 = 1.021 verificações.
Conferência ao vivo: portal + 18 sistemas em 200.

## Análise estática Semgrep (23/12/2026)

Skill semgrep instalada a pedido do dono (oficial, auditoria Safe/0
alertas) e scanner Semgrep 1.190.0 executado: regras p/javascript +
p/security-audit nos 18 sistemas (90 arquivos, 90 regras): **0 achados**.
Regras p/python + p/security-audit no gerador (gerar.py, traducao.py):
**0 achados**. Setor de análise estática coberto.
