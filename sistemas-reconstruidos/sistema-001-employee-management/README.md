# Sistema de Gestão de Funcionários

> **Sistema 001** da coleção de 18 sistemas reconstruídos — pasta independente dentro do repositório `sistemas-reconstruidos`.

## Descrição

Sistema de Gestão de Funcionários reconstruído fielmente a partir de fotografia de referência (engenharia reversa visual), em **Português do Brasil**, sem marca d'água nem elementos de rede social. Identidade visual própria em glassmorphism, com painel de indicadores, gráficos e tabela transcritos da foto original.

**Link público:** https://edvaldox3souza-dev.github.io/sistemas-reconstruidos/sistemas-reconstruidos/sistema-001-employee-management/

## Módulos

Painel, Funcionários, Presença, Folha de Pagamento, Desempenho, Departamentos, Relatórios, Configurações.

Todos os módulos são navegáveis pelo menu lateral e funcionam de verdade: cada um lista seus registros com busca, filtro por status, ordenação crescente/decrescente, paginação e estatísticas calculadas dos registros salvos. Os módulos **Relatórios/Análises** e **Configurações** trazem resumo por status, exportação e restauração dos dados.

## Funcionalidades

- Painel com indicadores, gráficos e tabela exatamente como transcritos da foto
- Busca global (aceita termo sem acento) e filtro por status
- Cadastro pelo botão **+ Adicionar Funcionário**, com validação: campo principal obrigatório, duplicado rejeitado, e-mail e percentuais validados
- Edição (✎) e exclusão (···, com confirmação) de registros
- Exportação e importação CSV em formato brasileiro (valida cabeçalho, ignora duplicados, com relatório)
- Botão para restaurar os dados originais da foto
- Acessibilidade: navegação por teclado, foco visível, contraste medido, redução de movimento
- Responsivo de 320px a telas grandes, sem rolagem horizontal
- Persistência local no navegador (`localStorage`, chave `recon-sistema-001-employee-management`)

## Como rodar

Abra `index.html` no navegador (funciona offline, sem instalar nada), ou sirva a pasta: `python3 -m http.server 8000` e acesse http://localhost:8000

## Arquivos desta pasta

- `index.html` — estrutura e conteúdo transcrito da foto
- `styles.css` — identidade visual própria deste sistema (glassmorphism da foto)
- `app.js` — navegação, busca, cadastro, edição, exclusão, ordenação, CSV
- `ANALISE.md` — mapa da foto: evidência visual × inferência, limites honestos
- `README.md` — esta descrição

## Limites honestos

Sem backend: os dados ficam no navegador de quem abre o sistema, sem login nem sincronização entre aparelhos. Indicadores e gráficos do painel são transcrição da foto, não cálculo sobre os registros locais. Ver `ANALISE.md`.

## Qualidade

Sistema coberto pelas suítes do repositório (homologação + auditoria extrema, 1.021 verificações nos 18 sistemas) e por análise estática Semgrep sem achados.
