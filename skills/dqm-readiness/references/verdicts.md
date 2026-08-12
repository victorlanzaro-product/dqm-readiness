# Severidade e vereditos

## Status de gate

- `ADEQUADO`: evidência suficiente para iniciar.
- `RESSALVA`: há risco ou melhoria pendente, mas existe caminho seguro, responsável e acompanhamento.
- `BLOQUEIO`: uma lacuna impede implementação responsável ou validação confiável.
- `NAO_APLICAVEL`: o gate não se aplica e a justificativa está registrada.

## Vereditos

- `APROVADO`: nenhum gate tem bloqueio ou ressalva.
- `APROVADO_COM_RESSALVAS`: não há bloqueio e existe ao menos uma ressalva.
- `BLOQUEADO`: existe ao menos um bloqueio.
- `EM_DESCOBERTA`: os artefatos ainda não permitem avaliar todos os gates; usar antes de tratar a entrada como candidata formal ao handoff.

## Regras

O pior achado prevalece. Não calcular média. Uma demanda com sete gates adequados e um bloqueio continua bloqueada.

Toda ressalva e todo bloqueio devem conter:

- evidência ou ausência observada;
- impacto;
- ação necessária;
- responsável;
- evidência esperada para fechamento.

Usar `EM_DESCOBERTA` quando faltarem artefatos básicos ou decisões suficientes para aplicar os gates. Não usar esse veredito para evitar declarar um bloqueio já conhecido.
