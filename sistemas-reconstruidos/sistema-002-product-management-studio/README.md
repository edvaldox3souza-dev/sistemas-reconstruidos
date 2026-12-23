# Estúdio de Gestão de Produtos — Sistema 002 reconstruído

Reconstrução fiel da foto 2 (engenharia reversa visual), sem marca d'água nem elementos de rede social.

## Como rodar
Abra `index.html` no navegador (funciona offline, sem instalar nada).
Ou sirva a pasta: `python3 -m http.server 8000` e acesse http://localhost:8000

## O que funciona
- Menu lateral navegável: Visão Geral, Produtos, Roteiro, Recursos, Sprints, Avaliações, Análises, Configurações.
- Painel com indicadores, gráficos e tabela exatamente como transcritos da foto.
- Busca global filtrando registros; ordenação clicando nos cabeçalhos.
- Cadastro de novo registro (botão "+ Novo Produto") com validação do campo principal.
- Exclusão de registro (botão ···, com confirmação).
- Exportação CSV dos registros.
- Persistência local no navegador (localStorage, chave `recon-sistema-002-product-management-studio`).

## Arquivos
- `index.html` — estrutura e conteúdo transcrito da foto
- `styles.css` — identidade visual própria deste sistema (glassmorphism da foto)
- `app.js` — navegação, busca, cadastro, exclusão, ordenação, exportação
- `ANALISE.md` — mapa da foto, evidência visual × inferência

## Limites honestos
Sem backend: dados ficam no navegador. Ver `ANALISE.md` para o que foi inferido.
