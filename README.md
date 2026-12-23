# Sistemas Reconstruídos — Engenharia Reversa Visual

Reconstrução fiel de **10 sistemas diferentes**, um por fotografia de referência.
Cada sistema é independente (pasta, identidade visual, dados e código próprios),
navegável e funcional, sem marca d'água nem elementos da plataforma onde as fotos foram publicadas.

## Sistemas

| # | Sistema | Pasta |
|---|---------|-------|
| 001 | Employee Management System | `sistemas-reconstruidos/sistema-001-employee-management` |
| 002 | Product Management Studio | `sistemas-reconstruidos/sistema-002-product-management-studio` |
| 003 | Finance Suite — Financial Management Center | `sistemas-reconstruidos/sistema-003-finance-suite` |
| 004 | Vendor Management Portal | `sistemas-reconstruidos/sistema-004-vendor-management-portal` |
| 005 | Campaign Management Suite | `sistemas-reconstruidos/sistema-005-campaign-management-suite` |
| 006 | Fleet Management System | `sistemas-reconstruidos/sistema-006-fleet-management-system` |
| 007 | Document Management Hub | `sistemas-reconstruidos/sistema-007-document-management-hub` |
| 008 | Risk Management Center | `sistemas-reconstruidos/sistema-008-risk-management-center` |
| 009 | Warehouse Management Control | `sistemas-reconstruidos/sistema-009-warehouse-management-control` |
| 010 | Learning Management System | `sistemas-reconstruidos/sistema-010-learning-management-system` |

## Como rodar

Abra `index.html` (portal com os 10 sistemas) ou o `index.html` de qualquer sistema.
Funciona offline, sem instalar nada e sem dependências externas.
Opcional: `python3 -m http.server 8000` na raiz e acesse http://localhost:8000

## O que funciona em cada sistema

- Menu lateral navegável com todos os módulos da foto.
- Dashboard com KPIs, gráficos (linha, donut, barras, roadmap, matriz de risco) e tabelas
  com os valores transcritos da fotografia.
- Busca global, ordenação por coluna, cadastro com validação, exclusão com confirmação,
  exportação CSV e persistência local no navegador (localStorage).

## Tecnologia

HTML + CSS + JavaScript puro (sem framework, sem CDN), um `index.html`/`styles.css`/`app.js`
por sistema. Gerador em `_gerador/gerar.py` (transcrição das fotos → sistemas).

## Evidência × inferência

Cada pasta tem `ANALISE.md` separando o que foi transcrito da foto do que foi inferido
(ex.: ações internas de módulos que a foto não mostra). Limite honesto: sem backend —
os dados ficam no navegador de quem abre.
