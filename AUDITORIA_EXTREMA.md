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
