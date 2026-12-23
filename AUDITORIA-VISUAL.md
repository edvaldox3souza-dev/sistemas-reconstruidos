# Auditoria Visual — Fotos × Sistemas Reconstruídos

Data: 22/12/2026. Método: captura atual dos 18 sistemas (1600×1050) comparada
lado a lado com a foto de referência de cada um. As montagens com as fotos
ficam só localmente (as fotos têm marca de rede social, que não é reproduzida
nem publicada). Busca via find-skills por skill de regressão visual: a mais
instalada tinha 366 instalações e autor desconhecido — não instalada sem
confirmação do dono, conforme a regra de auditar antes de instalar.

## Veredito honesto

**Não é idêntico às fotos.** É fiel em estrutura, ordem dos blocos, dados,
valores e família de cores de cada sistema — mas não é cópia pixel a pixel.

## O que bate com as fotos

- Menu lateral com os mesmos módulos, na mesma ordem.
- KPIs com os mesmos valores e variações transcritos.
- Mesmos gráficos, tabelas, cartões, kanban/funil e registros das fotos.
- Tema claro/escuro e cor de destaque de cada sistema preservados.
- Sem marca d'água nem elementos de rede social.

## Diferenças reais (todas as 18, em graus variados)

1. **Fundo:** as fotos têm fundo fotográfico com bolhas/bokeh e vidro líquido;
   os sistemas usam gradiente CSS liso.
2. **Vidro:** nas fotos os painéis são mais translúcidos, com desfoque e
   bordas luminosas grossas; nos sistemas são mais opacos e planos.
3. **Tipografia:** títulos e números dos KPIs são proporcionalmente menores
   que nas fotos.
4. **Ícones e avatar:** ícones genéricos de linha e inicial "S" no lugar da
   foto de perfil e dos ícones detalhados das fotos.
5. **Elementos adicionados por função:** busca, botão de cadastro, exportar
   CSV e a tabela de registros abaixo do painel não aparecem em várias fotos
   — existem para o sistema funcionar de verdade.
6. **Idioma:** textos em Português do Brasil (regra do dono) são mais longos
   que o inglês das fotos e mudam quebras de linha.
7. **Casos específicos:** no 013, a coluna direita (Progresso/Análises) fica
   abaixo em vez de ao lado dos KPIs; no 001, a tabela da foto é clara e a
   reconstruída é escura; cabeçalhos superiores largos de algumas fotos
   viraram barra de título dentro do conteúdo.

## Conclusão

Fidelidade estrutural e de dados: alta. Fidelidade visual pixel a pixel:
não atingida e não declarada. Aproximar mais exige uma passada dedicada de
design por sistema (fundo, vidro, tipografia e proporções), sem mexer nas
funcionalidades homologadas.

## Conferência com a skill visual-regression-tester (22/12/2026)

Skill instalada a pedido do dono (patricio0312rev/skills, 366 instalações;
auditoria: 1 arquivo SKILL.md, sem scripts; avaliações Gen Safe, Socket
0 alertas, Snyk Low). Método dela aplicado: baseline = foto, captura atual,
limiar de diferença por pixel 0,2. Resultado: média de **52,3% dos pixels
diferentes** nos 18 sistemas (menor: 08 com 28,1%; maior: 09 com 72,4%),
muito acima do limiar de aprovação da skill (1%). Ressalva honesta: a foto
inclui cenário de fundo, marca d'água e texto em inglês, o que infla o
número — mas confirma com medição o veredito: não é idêntico.

## Passada de design (22/12/2026, a pedido do dono)

Aplicada nos 18: painéis de vidro com mais desfoque/saturação e borda
luminosa, brilho de fundo mais presente, títulos e números de KPI maiores,
menu e botões com mais respiro e sombra colorida. Medição por pixel depois:
média de 52,6% diferentes (antes 52,3%) — a métrica é dominada pelo cenário
fotográfico, marca d'água e idioma das fotos, então não prova aproximação;
a comparação visual lado a lado mostra vidro/tipografia mais próximos.
Regressão funcional completa refeita após a passada.

## Passadas screenshot-to-code (22/12/2026)

Skill screenshot-to-code instalada a pedido do dono (1,8 mil instalações;
auditoria limpa) e método aplicado: comparar render × foto, corrigir as
maiores diferenças primeiro. Passada 2 nos 18: conteúdo dentro de um painel
grande de vidro como nas fotos, cabeçalho integrado ao painel, ícones de KPI
pequenos ao lado do rótulo (sem caixinha colorida). Medição por pixel:
média 52,3% diferentes — métrica dominada por cenário/marca/idioma da foto;
a estrutura visual ficou mais próxima. Diferenças restantes: fundo
fotográfico, avatar com foto, texto em português mais longo, elementos de
função ausentes nas fotos. Regressão completa refeita.

## Refinamento glassmorphism (22/12/2026)

Skill glassmorphism instalada a pedido do dono (4,2 mil instalações, MIT,
auditoria limpa) e aplicada nos 18: borda luminosa nos quatro lados, reflexo
especular diagonal nos cartões e foco visível por teclado. Medição por pixel:
média 51,7% diferentes (antes 52,3%). Regressão completa refeita: 360/360.

## Passada profunda frontend-design (22/12/2026)

Skill frontend-design oficial (Anthropic, 1,3M instalações) instalada a
pedido do dono e aplicada: proporções das fotos (menu mais largo, cantos
menores, tela mais cheia). Semelhança por pixel na área da interface
(recorte excluindo cenário das bordas e marca d'água): 51,3% antes,
50,5% depois — a métrica é dominada por fundo fotográfico e texto em outro
idioma; visualmente as proporções ficaram mais próximas. **90% de
semelhança por pixel não foi atingido** e não é atingível sem violar as
regras do dono (português, sem marca d'água, sistema funcional, sem usar a
foto como fundo). Regressão completa: 360/360.
