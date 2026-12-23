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
