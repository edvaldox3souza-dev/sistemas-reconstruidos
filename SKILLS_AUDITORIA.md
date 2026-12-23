# Auditoria de Skills (22/12/2026)

Descoberta via find-skills (catálogo skills.sh), buscas cruzadas por
categoria. Auditoria de cada candidata: instalações, autor, arquivos,
scripts, avaliações de segurança do catálogo (Gen/Socket/Snyk).

## Aprovadas e instaladas nesta operação
- web-design-guidelines (vercel-labs/agent-skills, 1M instalações) — Safe,
  0 alertas, só instruções. ESSENCIAL (UX/acessibilidade).
- responsive-design (wshobson/agents, 24,7K) — Safe, 0 alertas, só
  instruções. ALTA PRIORIDADE (responsividade).
- secure-code-review (securityskills/skills, 2K) — Safe, 0 alertas, só
  instruções. ALTA PRIORIDADE (segurança).

## Não instalada
- playwright-e2e-testing (bobmatnyc/claude-mpm-skills, 2,7K): o nome não
  resolveu na instalação (catálogo listou outras skills do pacote).
  Registrado sem inventar instalação. E2E segue coberto pela suíte própria
  de homologação + visual-regression-tester.

## Incompatíveis com a stack atual (HTML/CSS/JS puro, sem backend)
React/Next/TypeScript/Tailwind, APIs REST, Prisma/SQL, autenticação:
skills fortes existem (ex.: prisma 476K, fastify 125K, api-design 96K),
mas os 18 sistemas não têm servidor nem banco — instalar seria redundante
e sem uso real. Classificação: INCOMPATÍVEL (até existir backend).

## Desnecessárias/fracas
Candidatas abaixo de 1K instalações ou autor desconhecido nas categorias
de clone visual, tokens e orquestração: não instaladas pelo critério de
confiança da find-skills.
