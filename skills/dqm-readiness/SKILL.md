---
name: dqm-readiness
description: Avaliar se uma demanda está pronta para iniciar o desenvolvimento aplicando o Delivery Quality Model a problema e valor, histórias, regras de negócio, critérios de aceite, BDD, riscos, dependências, validação e handoff. Use antes de implementar features, durante refinamentos, na preparação da entrada de uma demanda em engenharia ou quando o usuário pedir um quality gate, Definition of Ready, revisão de história ou validação de requisitos. Produzir um veredito rastreável — APROVADO, APROVADO_COM_RESSALVAS, BLOQUEADO ou EM_DESCOBERTA — sem iniciar a implementação.
---

# DQM Readiness

Avaliar a qualidade de entrada da demanda. Encerrar no handoff aprovado; não implementar código, decompor tarefas técnicas detalhadas nem operar CI/CD como parte desta skill.

## Princípio central

Separar fatos, decisões, suposições e perguntas:

- Investigar fatos disponíveis nos artefatos e no repositório.
- Levar decisões de produto ao responsável humano.
- Registrar toda suposição; nunca apresentá-la como fato.
- Perguntar apenas o que altera o veredito ou a solução.

Tratar regra de negócio como unidade central e critério de aceite como comportamento observável. Exigir uma estratégia de prova, não necessariamente automação imediata, para cada critério relevante.

## Fluxo

### 1. Descobrir o contexto

Localizar demanda, histórias, documentação de domínio, decisões anteriores e evidências. Ler `CONTEXT.md`, ADRs e documentos de produto quando existirem. Não pedir ao usuário informações que possam ser encontradas.

Classificar a entrada como:

- demanda estruturada;
- ideia em descoberta;
- correção de demanda existente;
- handoff candidato para engenharia.

### 2. Montar o inventário

Listar problema, resultado esperado, atores, regras, histórias, critérios, dependências, riscos, responsáveis, evidências e itens fora do escopo. Marcar ausências sem preencher lacunas silenciosamente.

Ler [gates.md](references/gates.md) antes de avaliar. Para demandas com componente de IA, ler também [ai-readiness.md](references/ai-readiness.md).

### 3. Avaliar os gates

Avaliar cada gate como `ADEQUADO`, `RESSALVA`, `BLOQUEIO` ou `NAO_APLICAVEL`. Citar a evidência observada ou declarar que ela não foi encontrada.

Aplicar as regras de severidade e veredito de [verdicts.md](references/verdicts.md). Não usar pontuação média para esconder um bloqueio.

### 4. Resolver decisões bloqueantes

Separar perguntas por dependência. Fazer primeiro as perguntas cujas respostas desbloqueiam outras. Recomendar uma resposta quando houver base para isso, mas deixar a decisão explícita com o responsável.

Depois de cada resposta, atualizar suposições, perguntas e gates afetados. Parar de entrevistar quando o veredito puder ser emitido com honestidade.

### 5. Produzir os artefatos

Criar no diretório definido pelo usuário, ou em `docs/dqm/<slug>/` quando não houver convenção:

- `readiness.json`: estado canônico e verificável;
- `readiness.md`: relatório legível;
- `demand.md`: demanda consolidada, somente quando for necessário corrigir ou materializar o contexto.

Usar [readiness-schema.md](references/readiness-schema.md) para o JSON, [report-template.md](references/report-template.md) para o relatório e [demand-template.md](references/demand-template.md) para a demanda.

### 6. Validar mecanicamente

Executar, a partir da raiz do projeto:

```bash
python3 <diretorio-da-skill>/scripts/dqm_gate.py validate <caminho>/readiness.json
python3 <diretorio-da-skill>/scripts/dqm_gate.py report <caminho>/readiness.json --output <caminho>/readiness.md
```

Resolver erros estruturais ou inconsistências de veredito. Não mudar um achado apenas para o validador passar.

Se Python não estiver disponível, validar manualmente e rotular o resultado como `VALIDACAO_MANUAL`; não declarar que houve validação mecânica.

### 7. Entregar o gate

Apresentar:

1. veredito;
2. motivo em linguagem simples;
3. bloqueios e ressalvas;
4. ações, responsáveis e evidências esperadas;
5. localização dos artefatos;
6. próximo passo permitido.

Para `APROVADO` ou `APROVADO_COM_RESSALVAS`, declarar que a demanda pode seguir para especificação técnica ou desenvolvimento conforme a política da organização. Para `BLOQUEADO`, declarar o que precisa mudar antes do handoff. Para `EM_DESCOBERTA`, indicar as decisões que ainda precisam ser amadurecidas.

## Limites

- Não iniciar implementação.
- Não inventar aprovação, responsável ou evidência.
- Não converter toda preferência em bloqueio.
- Não exigir BDD para conteúdo puramente técnico sem comportamento de negócio; justificar `NAO_APLICAVEL`.
- Não aplicar os controles de IA a soluções sem componente de IA.
- Não confundir Definition of Ready com Definition of Done; ler [ready-vs-done.md](references/ready-vs-done.md) quando houver dúvida.

## Critério de conclusão

Concluir somente quando todos os oito gates tiverem status e evidência, o veredito for consistente com os achados, cada bloqueio ou ressalva tiver ação e responsável, e o JSON tiver passado na validação mecânica ou estiver explicitamente marcado como validação manual.
