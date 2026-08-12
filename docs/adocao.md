# Guia de adoção

## Começar com um piloto

Escolher uma feature real de complexidade média, com participação de Produto, Engenharia e QA. Evitar tanto uma alteração trivial quanto uma iniciativa estratégica enorme no primeiro uso.

## Ciclo recomendado

1. Executar a skill antes do refinamento final.
2. Revisar o relatório em conjunto.
3. Resolver bloqueios reais; não maquiar o gate.
4. Registrar ressalvas aceitas.
5. Acompanhar a feature durante a entrega.
6. Comparar problemas encontrados com o relatório inicial.
7. Ajustar critérios somente com evidência recorrente.

## Métricas úteis

- bloqueios identificados antes do desenvolvimento;
- decisões reabertas durante a implementação;
- critérios alterados depois do início;
- retrabalho causado por ambiguidade;
- defeitos associados a regra não documentada;
- tempo entre entrada e aprovação;
- ressalvas que se transformaram em incidentes.

Evitar usar quantidade de documentos, quantidade de critérios ou taxa de aprovação como métrica isolada. Elas incentivam burocracia e aprovação artificial.

## Governança

Definir localmente:

- quem pode aprovar;
- quais categorias de risco sempre bloqueiam;
- quando uma ressalva é aceitável;
- onde os artefatos ficam;
- quando o gate expira;
- quais mudanças exigem reavaliação.

## Anti-padrões de adoção

- usar o gate como formulário preenchido depois que decisões já foram tomadas;
- exigir todos os campos para toda demanda, independentemente do risco;
- transformar QA em único dono da qualidade;
- medir sucesso pelo número de demandas bloqueadas;
- permitir aprovação sem responsável pelas ressalvas;
- expandir o DQM para controlar implementação, deploy e operação.
