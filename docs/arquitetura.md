# Arquitetura da solução

## Duas superfícies

O repositório separa duas necessidades:

- documentação humana ampla, na raiz e em `docs/`;
- instruções operacionais enxutas, em `skills/dqm-readiness/`.

Essa divisão evita carregar toda a explicação do método no contexto do agente durante cada execução.

## Divulgação progressiva

O agente recebe primeiro o nome e a descrição da skill. Quando acionada, lê o fluxo principal do `SKILL.md`. Referências específicas são abertas somente quando necessárias:

- `gates.md`: sempre durante a avaliação;
- `verdicts.md`: ao classificar achados;
- `ai-readiness.md`: somente para soluções com IA;
- templates: somente ao produzir artefatos;
- `ready-vs-done.md`: quando houver confusão de fronteira.

## Contrato mecânico

`readiness.json` é o estado canônico. `readiness.md` é uma projeção para leitura humana.

O validador preserva invariantes simples e importantes:

- todos os gates foram considerados;
- o vocabulário é estável;
- um bloqueio não pode resultar em aprovação;
- pendências possuem ação e dono;
- o relatório humano pode ser regenerado.

## Limite da automação

O script não tenta interpretar a qualidade semântica da demanda. Essa decisão exige conhecimento de domínio, conversa e julgamento. Automatizar somente a integridade evita uma falsa sensação de precisão.

## Extensões futuras

Extensões possíveis:

- schema JSON formal;
- políticas organizacionais configuráveis;
- presets por risco ou domínio;
- integração com issue trackers;
- histórico de reavaliações;
- métricas de eficácia do gate;
- integração de saída com ferramentas spec-driven.
