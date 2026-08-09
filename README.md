<div align="center">

# Ventura Studio

### Hub e catálogo canônico do ecossistema Ventura Labs AI

IA aplicada, agentes, segurança, engenharia de software, automação, produtos e pesquisa com foco em evidência verificável.

[![License](https://img.shields.io/github/license/venturalabs-ai/ventura-studio)](LICENSE)
[![Author](https://img.shields.io/badge/autor-Wemerson%20Mota%20de%20Oliveira-blue)](https://github.com/venturalabs-ai)

</div>

## Visão do portfólio

O ecossistema é organizado por **importância arquitetural** e **funcionalidade real**, não por ordem alfabética, tamanho do repositório ou quantidade de badges.

Prioridades:

- **P0 — Core crítico:** componentes dos quais vários outros repositórios dependem.
- **P1 — Flagships funcionais:** produtos e frameworks com utilidade direta e implementação relevante.
- **P2 — Creative AI:** frameworks e laboratórios de mídia/experiência multimodal.
- **P3 — Domain Labs:** experimentos de domínio que ainda devem permanecer explicitamente em incubação.
- **P4 — Knowledge & Curation:** conhecimento, referências e estruturas educacionais de suporte.
- **P5 — Quarantine / Cleanup:** repositórios sem função operacional comprovada no momento.

> Prioridade não é certificação de produção. Um projeto só deve ser descrito como `production-grade` quando testes/evals, CI, segurança, proveniência e release do commit publicado sustentarem essa afirmação.

## P0 — Core crítico

| Repositório | Papel canônico | Funcionalidade atual | Prioridade |
|---|---|---|---|
| [ventura.system](https://github.com/venturalabs-ai/ventura.system) | control plane / orquestrador multimodelo | roteamento por custo, qualidade, risco e latência; Context Compiler; budgets; champion/challenger; telemetria | **P0** |
| [Ventura.SEG](https://github.com/venturalabs-ai/Ventura.SEG) | segurança de execução de agentes | permissões, DLP, gateway de entrada, credenciais, Vault opcional, sandbox, auditoria e testes de segurança | **P0** |
| [ventura.build](https://github.com/venturalabs-ai/ventura.build) | plataforma compartilhada de engenharia | baselines reutilizáveis, Autonomy Gate, security/SBOM, release standard e feedback de falhas | **P0** |
| [ventura.toolkit](https://github.com/venturalabs-ai/ventura.toolkit) | SDK compartilhado | contratos estruturados de tarefa, validação e resultado; contexto compacto | **P0** |
| [ventura-studio](https://github.com/venturalabs-ai/ventura-studio) | governança e catálogo | fonte de verdade do portfólio, maturidade, prioridades e critérios de promoção | **P0** |

### Dependência arquitetural recomendada

```text
USUÁRIO / OBJETIVO
        ↓
ventura.system
  task + context + budget + routing
        ↓
ventura.toolkit
  contratos estruturados
        ↓
AGENTE / PRODUTO
        ↓
Ventura.SEG
  permissions + DLP + secrets + sandbox
        ↓
TOOLS / APIs / GitHub / CODE
        ↓
VALIDATOR / EVALS
        ↓
ventura.build
  CI + security + release + evidence
        ↓
TELEMETRIA → ventura.system
```

## P1 — Flagships funcionais

| Repositório | Tipo | Função | Estado funcional |
|---|---|---|---|
| [ventura-pro-agro](https://github.com/venturalabs-ai/ventura-pro-agro) | aplicação | apoio ao planejamento agrícola por município com FastAPI, clima, ZARC e custos | **aplicação executável** |
| [ventura.autor](https://github.com/venturalabs-ai/ventura.autor) | framework multiagente | roteamento editorial, memória, pesquisa/fatos, voz, revisão e evals | **framework executável** |
| [ventura-aifree](https://github.com/venturalabs-ai/ventura-aifree) | aplicação web | mapa de ferramentas de IA, cadastro, tracking e painel local | **funcional com limites client-side** |
| [ventura-agents](https://github.com/venturalabs-ai/ventura-agents) | biblioteca de agentes | 10 agentes reutilizáveis de negócio | **framework/prompt library** |
| [ventura-agents-2](https://github.com/venturalabs-ai/ventura-agents-2) | biblioteca de agentes | 10 agentes complementares de negócio e tecnologia | **framework/prompt library** |
| [ventura-pro](https://github.com/venturalabs-ai/ventura-pro) | agente de engenharia | agente e regras de engenharia para OpenCode | **agente reutilizável; não é app independente** |

## P2 — Creative AI

| Repositório | Função | Estado |
|---|---|---|
| [ventura-art](https://github.com/venturalabs-ai/ventura-art) | prompts, configuração e workflows para arte/vídeo/animação generativa | framework; renderização ocorre em provedores externos |
| [Ventura.ai-animation](https://github.com/venturalabs-ai/Ventura.ai-animation) | academia/laboratório de animação com IA | base Next.js funcional; experiência principal ainda em evolução |
| [ventura-vision](https://github.com/venturalabs-ai/ventura-vision) | visão computacional / multimodal | incubação |
| [ventura-voice](https://github.com/venturalabs-ai/ventura-voice) | voz / áudio com IA | incubação |
| [ventura-genart](https://github.com/venturalabs-ai/ventura-genart) | arte generativa | incubação |
| [ventura-social](https://github.com/venturalabs-ai/ventura-social) | IA aplicada a social/media workflows | incubação |
| [ventura-game](https://github.com/venturalabs-ai/ventura-game) | IA aplicada a jogos | incubação |

## P3 — Domain Labs

| Repositório | Função | Estado |
|---|---|---|
| [ventura-bio](https://github.com/venturalabs-ai/ventura-bio) | bioinformática com IA | incubação com componentes determinísticos iniciais |
| [ventura-robo](https://github.com/venturalabs-ai/ventura-robo) | robótica / simulação com IA | incubação; uso físico exige controles próprios de segurança |
| [ventura-sec](https://github.com/venturalabs-ai/ventura-sec) | laboratório defensivo de cibersegurança com IA | incubação; complementa Ventura.SEG e não o substitui |

## P4 — Knowledge & Curation

Estes repositórios apoiam o ecossistema, mas não devem competir visualmente com os flagships enquanto forem predominantemente curadoria, documentação ou material educacional.

| Repositório | Função |
|---|---|
| [ventura.learn](https://github.com/venturalabs-ai/ventura.learn) | trilhas de aprendizado |
| [ventura.apis](https://github.com/venturalabs-ai/ventura.apis) | catálogo e práticas de integração com APIs |
| [ventura.roadmap](https://github.com/venturalabs-ai/ventura.roadmap) | roadmaps e evolução planejada |
| [ventura.algorithms](https://github.com/venturalabs-ai/ventura.algorithms) | algoritmos, estruturas e otimização |
| [ventura.interview](https://github.com/venturalabs-ai/ventura.interview) | preparação para entrevistas |
| [ventura.awesome](https://github.com/venturalabs-ai/ventura.awesome) | curadoria de recursos |
| [ventura.opensource](https://github.com/venturalabs-ai/ventura.opensource) | referências e materiais open source |

## P5 — Quarantine / Cleanup

| Repositório | Situação | Ação recomendada |
|---|---|---|
| `demo-repository` | privado e vazio no inventário atual | manter fora do portfólio público; arquivar ou excluir somente após decisão explícita |

## Repositórios recomendados para destaque no perfil

Para apresentar o ecossistema de forma equilibrada, os seis representantes recomendados são:

1. **ventura.system** — inteligência de orquestração;
2. **Ventura.SEG** — segurança;
3. **ventura-pro-agro** — aplicação funcional;
4. **ventura.autor** — sistema multiagente aplicado;
5. **ventura.build** — engenharia, CI e governança;
6. **ventura-studio** — mapa do ecossistema.

Se o objetivo do perfil for priorizar demonstrações visuais para usuários finais, `ventura-aifree` pode substituir `ventura.build` no conjunto público de destaque, sem alterar a importância arquitetural do `ventura.build`.

## Limites de escopo e prevenção de duplicidade

Alguns repositórios têm nomes próximos, mas devem manter papéis diferentes:

- `Ventura.SEG` = segurança de agentes e execução; `ventura-sec` = laboratório defensivo experimental.
- `ventura-agents` = coleção principal de agentes de negócio; `ventura-agents-2` = coleção complementar. Novos agentes devem evitar duplicar domínio entre as duas coleções.
- `ventura-art` = framework de prompts/workflows; `Ventura.ai-animation` = aplicação/laboratório educacional; `ventura-genart` = experimento de arte generativa.
- `ventura.system` = decisões de roteamento e budget; `ventura.build` = gates de engenharia; `ventura.toolkit` = contratos compartilhados. Esses três não são repositórios de curadoria.

## Critérios de promoção

Um repositório sobe de prioridade/maturidade apenas com evidência compatível com seu tipo. Conforme aplicável:

- comportamento executável demonstrável;
- testes funcionais e/ou evals versionados;
- CI bloqueante e reproduzível;
- Actions externas pinadas por SHA imutável;
- análise de dependências e secrets;
- threat model quando houver superfície de segurança;
- SBOM/proveniência quando aplicável;
- release SemVer e changelog quando houver artefato distribuível;
- métricas publicadas somente a partir de resultados verificáveis;
- nenhuma afirmação de certificação, segurança absoluta ou produção sem evidência correspondente.

## Fonte de verdade legível por máquina

O catálogo equivalente está versionado em:

```text
config/repository-portfolio.json
```

Automação deve consumir esse arquivo em vez de inferir importância pelo nome do repositório.

## Método Ventura

**Explore → Compile → Constrained Replay → Regenerate**

Caminhos validados devem virar código, testes, workflows, contratos ou Skills reutilizáveis. Reexplorar somente quando requisitos ou evidências mudarem.

## Autor

Wemerson Mota de Oliveira — Ventura Labs AI
