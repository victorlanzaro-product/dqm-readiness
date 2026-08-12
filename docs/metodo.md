# Método DQM Readiness

## 1. Tese

Qualidade de software começa antes do código. Uma demanda pronta para desenvolvimento precisa expressar intenção, regras, limites e formas de validação de modo suficiente para que Produto, Engenharia e QA compartilhem a mesma compreensão.

O DQM Readiness não promete remover toda incerteza. Ele diferencia incerteza aceitável de ambiguidade perigosa.

## 2. Fundamentos

O método combina:

- 3Ws para intenção da história;
- INVEST como lente de qualidade;
- 3Cs para colaboração;
- BDD para exemplos observáveis;
- QA antecipado para estratégia de prova;
- rastreabilidade entre demanda, regras, critérios e evidências;
- gate mecânico para integridade do relatório.

## 3. Unidade central

A regra de negócio é a unidade central. A história fornece contexto; o critério torna o comportamento observável; a evidência mostra como confirmar o resultado.

```text
US-xxx → BR-xxx → AC-xxx → EV-xxx
```

Essa rastreabilidade deve ser proporcional ao risco. Demandas pequenas não precisam de uma burocracia de IDs; comportamentos críticos, regulados ou complexos se beneficiam dela.

## 4. Qualidade suficiente

O gate não procura documentação perfeita. Procura respostas suficientes para quatro perguntas:

1. Sabemos por que construir?
2. Sabemos qual comportamento precisa existir?
3. Sabemos quais limites e riscos respeitar?
4. Saberemos provar que funcionou?

## 5. Participação de QA

QA participa antes da implementação para ajudar a descobrir exemplos, exceções, riscos e pontos de observação. Isso não transfere a responsabilidade de qualidade para QA; torna a validação uma decisão compartilhada.

## 6. Evidência

Evidência pode ser teste automatizado, homologação, inspeção, teste de contrato, métrica, simulação ou aprovação formal. O tipo depende do risco e do comportamento.

Cada evidência deve responder:

- o que ela prova;
- onde o comportamento é observado;
- quem é responsável;
- quando ela será produzida.

## 7. Gate e reavaliação

O relatório registra o estado de uma demanda em um momento. Mudanças relevantes em regra, escopo, dependência ou risco invalidam o veredito anterior e exigem reavaliação dos gates afetados.
