# Sistema de Gestão de Funcionários — Sistema 001 reconstruído

Reconstrução fiel da foto 1 (engenharia reversa visual), sem marca d'água nem elementos de rede social.

## Como rodar
Abra `index.html` no navegador (funciona offline, sem instalar nada).
Ou sirva a pasta: `python3 -m http.server 8000` e acesse http://localhost:8000

## O que funciona
- Menu lateral navegável: Painel, Funcionários, Presença, Folha de Pagamento, Desempenho, Departamentos, Relatórios, Configurações.
- Painel com indicadores, gráficos e tabela exatamente como transcritos da foto.
- Busca global filtrando registros; ordenação clicando nos cabeçalhos.
- Cadastro de novo registro (botão "+ Adicionar Funcionário") com validação: campo principal obrigatório, duplicado rejeitado, e-mail e percentuais validados.
- Edição de registro (botão ✎) e exclusão (botão ···, com confirmação).
- Busca global, filtro por status, ordenação crescente/decrescente e paginação nos módulos.
- Exportação e importação CSV (importação valida cabeçalho e ignora duplicados, com relatório).
- Estatísticas do módulo calculadas dos registros salvos; botão para restaurar os dados originais da foto.
- Persistência local no navegador (localStorage, chave `recon-sistema-001-employee-management`).

## Arquivos
- `index.html` — estrutura e conteúdo transcrito da foto
- `styles.css` — identidade visual própria deste sistema (glassmorphism da foto)
- `app.js` — navegação, busca, cadastro, exclusão, ordenação, exportação
- `ANALISE.md` — mapa da foto, evidência visual × inferência

## Limites honestos
Sem backend: dados ficam no navegador. Ver `ANALISE.md` para o que foi inferido.
