# Gates do DQM Readiness

## Sumário

1. Regras de avaliação
2. Os oito gates
3. Práticas de apoio

## Regras de avaliação

Avaliar qualidade suficiente para começar, não perfeição documental. Usar evidência concreta. Registrar `NAO_APLICAVEL` somente com justificativa.

## Os oito gates

### DQM-G01 — Problema e valor

Confirmar que o problema está descrito da perspectiva de quem o vive, que existe resultado esperado e que a demanda não parte diretamente de uma solução sem explicar a necessidade.

Bloquear quando não for possível dizer qual problema será resolvido ou qual resultado permitiria avaliar sucesso.

### DQM-G02 — Atores e processo

Identificar usuários, responsáveis, sistemas participantes, processo atual e mudança desejada. Exigir AS-IS/TO-BE apenas quando o fluxo de negócio for relevante.

Bloquear quando o ator que toma uma decisão ou recebe o resultado estiver indefinido.

### DQM-G03 — História e escopo

Aplicar os 3Ws — quem, o quê e por quê — e usar INVEST como lente, não como ritual. Verificar limites, fora do escopo e possibilidade de uma entrega verificável.

Bloquear histórias dependentes de interpretações incompatíveis ou escopo sem fronteira mínima.

### DQM-G04 — Regras de negócio

Registrar regras, exceções, cálculos, estados, permissões e comportamento de erro. Dar IDs `BR-xxx` às regras que precisam de rastreabilidade.

Bloquear quando uma regra necessária à implementação ainda depende de decisão não tomada.

### DQM-G05 — Critérios e BDD

Exigir critérios observáveis. Usar Dado/Quando/Então para comportamentos de negócio e exemplos concretos para cálculos, datas, limites e exceções.

Cada critério relevante deve declarar tipo de prova e ponto de observação. Bloquear critérios críticos vagos, contraditórios ou sem forma de validação.

### DQM-G06 — Dependências, riscos e restrições

Mapear integrações, dados, segurança, privacidade, conformidade, dependências externas, migração e disponibilidade operacional. Classificar probabilidade e impacto quando isso ajudar a decisão.

Bloquear dependência indispensável sem dono ou restrição que torne a solução inviável.

### DQM-G07 — Estratégia de validação

Definir como Produto, Engenharia e QA saberão que a demanda foi atendida. Associar critérios a testes, inspeção, homologação, contrato, métrica ou outra evidência adequada.

Bloquear quando nenhum mecanismo confiável consegue distinguir sucesso de falha.

### DQM-G08 — Handoff e governança

Confirmar responsáveis por decisões, aceite, dependências e ressalvas. Garantir que artefatos estejam localizáveis e que o próximo passo esteja explícito.

Bloquear aprovação sem autoridade identificável ou pendência crítica sem responsável.

## Práticas de apoio

- **3Cs:** Card registra; Conversation alinha; Confirmation prova.
- **INVEST:** usar como diagnóstico de qualidade da história.
- **BDD:** transformar exemplos de negócio em comportamento inequívoco.
- **QA antecipado:** participar da definição da estratégia de prova, não apenas da execução final.
- **Rastreabilidade:** manter `US-xxx → BR-xxx → AC-xxx → EV-xxx` quando a complexidade justificar.
