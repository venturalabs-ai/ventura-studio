<div align="center">

# Ventura Studio

### Hub e catálogo canônico do ecossistema Ventura Labs AI

IA aplicada, agentes, segurança, engenharia de software, automação, produtos e pesquisa com foco em evidência verificável.

[![License](https://img.shields.io/github/license/venturalabs-ai/ventura-studio)](LICENSE)
[![Author](https://img.shields.io/badge/autor-Wemerson%20Mota%20de%20Oliveira-blue)](https://github.com/venturalabs-ai)

</div>

## Inventário canônico

O inventário público acessível em **9 de agosto de 2026** contém **28 repositórios**. A classificação considera importância arquitetural, funcionalidade real, maturidade e papel no ecossistema; não presume que todos os projetos sejam production-grade.

> Fonte de verdade legível por máquina: [`config/repository-portfolio.json`](config/repository-portfolio.json).

## P0 — Core crítico

| Repositório | Papel | Evidência funcional esperada |
|---|---|---|
| [ventura.system](https://github.com/venturalabs-ai/ventura.system) | control plane multimodelo | routing, budgets, Context Compiler, telemetry e testes |
| [ventura.SEG](https://github.com/venturalabs-ai/ventura.SEG) | segurança de execução de agentes | permissions, DLP, secrets, sandbox, CI, Security e CodeQL |
| [ventura.build](https://github.com/venturalabs-ai/ventura.build) | engenharia e governança | baselines, Autonomy Gate, SBOM e release policy |
| [ventura.toolkit](https://github.com/venturalabs-ai/ventura.toolkit) | SDK compartilhado | contratos estruturados e testes |
| [ventura-studio](https://github.com/venturalabs-ai/ventura-studio) | catálogo e governança | inventário, maturidade e critérios de promoção |

```text
USUÁRIO / OBJETIVO
        ↓
ventura.system
        ↓
ventura.toolkit
        ↓
AGENTE / PRODUTO
        ↓
ventura.SEG
        ↓
TOOLS / APIs / GitHub / CODE
        ↓
VALIDATOR / EVALS
        ↓
ventura.build
        ↓
TELEMETRIA / FEEDBACK
```

## P1 — Flagships funcionais

| Repositório | Papel | Estado |
|---|---|---|
| [ventura-pro-agro](https://github.com/venturalabs-ai/ventura-pro-agro) | apoio à decisão agrícola | aplicação executável |
| [ventura.autor](https://github.com/venturalabs-ai/ventura.autor) | framework editorial multiagente | framework executável |
| [ventura-aifree](https://github.com/venturalabs-ai/ventura-aifree) | mapa web de ferramentas de IA | funcional, com limites client-side |
| [ventura-agents1](https://github.com/venturalabs-ai/ventura-agents1) | biblioteca principal de agentes de negócio | prompt/framework library |
| [ventura-agents-2](https://github.com/venturalabs-ai/ventura-agents-2) | agentes complementares | prompt/framework library |
| [ventura-pro](https://github.com/venturalabs-ai/ventura-pro) | agente de engenharia | agente reutilizável |

## P2 — Creative AI

`ventura-art` · `Ventura.ai-animation` · `ventura-vision` · `ventura-voice` · `ventura-genart` · `ventura-social` · `ventura-game`

Esses projetos cobrem mídia generativa, animação, visão, voz, arte, social e jogos. Laboratórios devem permanecer explicitamente marcados como incubação enquanto não houver evidência suficiente para promoção.

## P3 — Domain Labs

`ventura-bio` · `ventura-robo` · `ventura-sec`

São laboratórios de bioinformática, robótica e cibersegurança defensiva. `ventura-sec` complementa `ventura.SEG`; não substitui a camada de segurança do ecossistema.

## P4 — Knowledge & Curation

`ventura.learn` · `ventura.apis` · `ventura.roadmap` · `ventura.algorithms` · `ventura.interview` · `ventura.awesome` · `ventura.opensource`

Esses repositórios apoiam aprendizado, integração e curadoria. Não devem ser apresentados como produtos executáveis quando sua função predominante for documentação ou referência.

## Repositórios recomendados para destaque

1. **ventura.system** — orquestração;
2. **ventura.SEG** — segurança;
3. **ventura-pro-agro** — aplicação funcional;
4. **ventura.autor** — multiagentes aplicados;
5. **ventura.build** — engenharia e CI;
6. **ventura-studio** — mapa do ecossistema.

`ventura-aifree` pode substituir `ventura.build` em uma vitrine orientada a usuários finais sem alterar a prioridade arquitetural do `ventura.build`.

## Política de naming

Para **novos repositórios**, o padrão preferencial é:

```text
ventura-<dominio>
```

Exemplos: `ventura-vision`, `ventura-voice`, `ventura-social`.

Os nomes legados com ponto, maiúsculas ou sufixos (`ventura.system`, `ventura.SEG`, `Ventura.ai-animation`, `ventura-agents1`) **não são renomeados automaticamente**. Qualquer rename deve ser uma migração explícita, com verificação de badges, workflows, manifests, links e integrações.

## Limites de escopo e duplicidade

- `ventura.SEG` = segurança de execução; `ventura-sec` = laboratório defensivo.
- `ventura-agents1` = coleção principal; `ventura-agents-2` = coleção complementar.
- `ventura-art` = framework de prompts/workflows; `Ventura.ai-animation` = laboratório educacional; `ventura-genart` = laboratório de arte generativa.
- `ventura.system` = routing/budget; `ventura.build` = gates de engenharia; `ventura.toolkit` = contratos compartilhados.

## Critérios de promoção

Um projeto só sobe de maturidade quando houver evidência compatível com seu tipo, incluindo quando aplicável:

- comportamento executável;
- testes funcionais e/ou evals versionados;
- CI reproduzível;
- Actions externas pinadas por SHA imutável;
- análise de dependências e secrets;
- threat model para superfícies de segurança;
- SBOM/proveniência;
- release SemVer e changelog para artefatos distribuíveis;
- métricas derivadas de resultados verificáveis, nunca de afirmações manuais.

## Método Ventura

**Explore → Compile → Constrained Replay → Regenerate**

Caminhos validados devem virar código, testes, workflows, contratos ou Skills reutilizáveis.

## Autor

Wemerson Mota de Oliveira — Ventura Labs AI
