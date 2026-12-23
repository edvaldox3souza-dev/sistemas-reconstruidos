# Central de Gestão de Documentos — Sistema 007 reconstruído

Reconstrução fiel da foto 7 (engenharia reversa visual), sem marca d'água nem elementos de rede social.

## Como rodar
Abra `index.html` no navegador (funciona offline, sem instalar nada).
Ou sirva a pasta: `python3 -m http.server 8000` e acesse http://localhost:8000

## O que funciona
- Menu lateral navegável: Painel, Documentos, Pastas, Compartilhados, Recent, Lixeira, Fluxos de Trabalho, Configurações.
- Painel com indicadores, gráficos e tabela exatamente como transcritos da foto.
- Busca global filtrando registros; ordenação clicando nos cabeçalhos.
- Cadastro de novo registro (botão "+ Enviar") com validação do campo principal.
- Exclusão de registro (botão ···, com confirmação).
- Exportação CSV dos registros.
- Persistência local no navegador (localStorage, chave `recon-sistema-007-document-management-hub`).

## Arquivos
- `index.html` — estrutura e conteúdo transcrito da foto
- `styles.css` — identidade visual própria deste sistema (glassmorphism da foto)
- `app.js` — navegação, busca, cadastro, exclusão, ordenação, exportação
- `ANALISE.md` — mapa da foto, evidência visual × inferência

## Limites honestos
Sem backend: dados ficam no navegador. Ver `ANALISE.md` para o que foi inferido.
