# Verification Ledger — 2026-08-09

Este documento registra evidências observadas durante a rodada de manutenção do ecossistema público acessível à integração GitHub da Ventura Labs AI. A fonte legível por máquina é [`config/verification-ledger.json`](../config/verification-ledger.json).

## Escopo

- Organização acessível: `venturalabs-ai`.
- Inventário público observado: **28 repositórios**.
- Backlog de PRs no início da rodada: **56 abertos**.
- Backlog após a triagem e os merges validados: **1 PR externo bloqueado** (`ventura.autor#12`).
- Nenhum repositório foi removido ou renomeado nesta rodada.
- Nenhuma proteção de branch ou Ruleset foi enfraquecida ou contornada.

## Segurança e supply chain

A rodada consolidou referências imutáveis de GitHub Actions nos projetos com workflows executáveis auditados, incluindo `ventura.SEG`, `ventura-pro-agro`, `ventura-pro`, `ventura-agents1`, `ventura-art`, `ventura-aifree`, `Ventura.ai-animation`, `ventura-vision`, `ventura-voice`, `ventura-game`, `ventura-genart` e `ventura-social`.

No `ventura.SEG`, CI, Security, CodeQL, Ventura Autonomy Gate e Ventura Production Standard passaram no mesmo head antes do merge da modernização. O repositório também passou a fornecer `scripts/validate_check_names.sh`, um auditor somente leitura para comparar nomes reais de check-runs/status contexts antes de configurar required checks.

## Evals verificáveis

Evidências de evals ou testes comportamentais versionados estão presentes nos seguintes componentes de maior relevância:

- `ventura.system`: testes funcionais do router, verificação de freshness do model registry e benchmark smoke do routing.
- `ventura-agents1`: workflow Agent Evals e eval gate no Release.
- `ventura-agents-2`: behavioral evals e Autonomy Gate.
- `ventura-pro`: Agent Evals, casos semânticos e scorer de outputs externos.
- `ventura.autor`: Agent Evals, casos semânticos e scorer de outputs externos; o PR consolidado permanece bloqueado apenas pela regra externa de required checks.

## Release gates verificáveis

A existência de um workflow de release não significa que uma nova GitHub Release tenha sido publicada nesta rodada. O que foi validado é a **política de publicação** antes da criação do release.

- `ventura.SEG`: SemVer/VERSION, testes, cobertura, Bandit, `pip-audit`, SPDX SBOM e `SHA256SUMS`.
- `ventura-pro-agro`: SemVer/project version, Ruff, cobertura mínima de 80%, Bandit, `pip-audit`, SPDX SBOM e `SHA256SUMS`.
- `ventura-pro`: SemVer/VERSION, eval gate, proveniência, SPDX SBOM e `SHA256SUMS`.
- `ventura-agents1`: SemVer/VERSION, eval gate, proveniência, SPDX SBOM e `SHA256SUMS`.
- `ventura-aifree`: SemVer/VERSION, testes, lint, build, SPDX SBOM e `SHA256SUMS`.
- `Ventura.ai-animation`: SemVer/VERSION, testes, lint, build, SPDX SBOM e `SHA256SUMS`.

## Dependências: decisões baseadas em CI

### Aprovadas e integradas

- `@types/node` 26 em `ventura-aifree`.
- `@types/node` 26 em `Ventura.ai-animation`.
- Vitest 4.1.10 em `Ventura.ai-animation`.

### Mantidas na versão compatível

- ESLint 10 em `ventura-aifree` e `Ventura.ai-animation`: lint falhou com a stack atual do `eslint-config-next@16.3.0`/plugins compatíveis com ESLint 9.
- TypeScript 7 em `ventura-aifree` e `Ventura.ai-animation`: `typescript-eslint@8.66.0` declarou suporte abaixo de TypeScript 6.1 e rejeitou TS 7 durante o lint.

Esses majors não foram forçados por overrides nem por desativação de lint.

## Bloqueios externos remanescentes

### `ventura.autor#12`

O head consolidado passou CI, Security, Supply Chain, Agent Evals e Ventura Repository Security Baseline, sem review threads. A API de merge continuou recusando a operação com a mensagem de que **2 de 2 required status checks estão `expected`**. Isso requer ajuste administrativo dos contexts obsoletos em Branch Protection/Rulesets; a integração atual não expõe essa administração.

### README de perfil da organização

Os repositórios `venturalabs-ai/.github` e `venturalabs-ai/venturalabs-ai` não existem no escopo observado. A integração atual não expõe criação de repositório, portanto o README de perfil não pode ser instalado até que o repositório apropriado seja criado externamente e autorizado à integração.

### Segundo namespace `venturalabsAI`

O namespace `venturalabsAI` não está conectado à integração GitHub disponível nesta sessão. Nenhuma alteração é declarada nesse namespace.

## Interpretação

Este ledger registra evidência técnica e limitações observadas. Ele não declara uma nota objetiva de qualidade, proteção total, ausência absoluta de vulnerabilidades ou estado `production-grade` para todo o portfólio. Qualquer pontuação pública deve ser derivada de critérios auditáveis e revisada quando workflows, dependências ou regras de repositório mudarem.
