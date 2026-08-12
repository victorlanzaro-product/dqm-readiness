# DEM-001 — Notificação de vencimento

## Problema e resultado esperado

Clientes esquecem vencimentos e recebem encargos. O produto deve avisar com 48 horas de antecedência e reduzir ocorrências de atraso evitável.

## Atores e processo

Cliente recebe a notificação. O serviço de cobrança fornece o vencimento. Produto acompanha a métrica de entrega.

## Histórias

### US-001 — Receber aviso

Como cliente com cobrança futura, quero receber um aviso antes do vencimento, para evitar encargos por esquecimento.

## Regras de negócio

### BR-001 — Antecedência

Enviar uma única notificação 48 horas antes do vencimento, considerando `America/Sao_Paulo`.

### BR-002 — Consentimento

Não enviar para clientes que desativaram comunicações de cobrança.

## Critérios de aceite

### AC-001 — Envio no prazo

- **Dado** um cliente elegível com cobrança a vencer
- **Quando** faltarem 48 horas para o vencimento
- **Então** uma notificação deve ser solicitada uma única vez
- **Prova:** teste de integração no serviço público de agendamento

### AC-002 — Respeito ao consentimento

- **Dado** um cliente que desativou comunicações
- **Quando** chegar a janela de 48 horas
- **Então** nenhuma notificação deve ser solicitada
- **Prova:** teste de integração no mesmo ponto de observação

## Dependências e riscos

O provedor de notificação já está contratado. A disponibilidade será tratada pelo retry existente.

## Suposições

Nenhuma.

## Perguntas abertas

Quem será responsável por acompanhar a taxa de entrega depois da implantação?

## Fora do escopo

Escolha de canal e alteração do provedor.

## Responsáveis e aprovações

Produto aprova regras e aceite. Engenharia aprova viabilidade. QA aprova estratégia de validação.
