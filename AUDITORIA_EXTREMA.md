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
