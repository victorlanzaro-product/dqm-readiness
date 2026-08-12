# DQM Readiness

**Um quality gate para garantir que a demanda entre bem no desenvolvimento.**

O DQM Readiness é uma skill para agentes de IA que avalia se uma demanda possui clareza, regras de negócio, critérios de aceite, riscos, responsáveis e estratégia de validação suficientes para iniciar o desenvolvimento.

```text
Contexto de negócio
        ↓
Descoberta e refinamento
        ↓
┌──────────────────────┐
│  DQM READINESS GATE  │
└──────────────────────┘
        ↓
SPEC aprovada para engenharia
        ↓
Desenvolvimento, testes e auditoria
```

O DQM termina no handoff. Ele não implementa a feature. Seu papel é impedir que ambiguidades importantes sejam descobertas somente depois que o código começou.

## Por que existe

Demandas frequentemente chegam a Engenharia com sintomas como:

- solução descrita sem problema claro;
- história sem regra de negócio;
- critério de aceite subjetivo;
- exceções descobertas durante o desenvolvimento;
- dependência externa sem responsável;
- QA envolvido apenas no final;
- aprovação sem evidência;
- Definition of Ready confundida com Definition of Done.

O DQM transforma esses riscos em um gate explícito, rastreável e parcialmente verificável por máquina.

## O que a skill entrega

Para cada demanda, a skill produz:

- `readiness.json`: estado canônico dos oito gates;
- `readiness.md`: relatório legível para Produto, Engenharia e QA;
- `demand.md`: consolidação opcional da demanda;
- veredito claro;
- bloqueios e ressalvas com ação, responsável e evidência esperada;
- próximo passo permitido.

## Vereditos

| Veredito | Significado |
|---|---|
| `APROVADO` | A demanda pode seguir sem pendências conhecidas. |
| `APROVADO_COM_RESSALVAS` | Pode seguir com pendências controladas, responsáveis e acompanhamento. |
| `BLOQUEADO` | Existe uma lacuna que impede implementação responsável ou validação confiável. |
| `EM_DESCOBERTA` | A ideia ainda não possui maturidade suficiente para ser tratada como candidata ao handoff. |

O pior achado prevalece. O método não usa média: sete gates adequados não anulam um bloqueio crítico.

## Os oito gates

1. **Problema e valor** — qual problema será resolvido e qual resultado importa?
2. **Atores e processo** — quem participa e como o processo muda?
3. **História e escopo** — quem precisa de quê, por quê e dentro de quais limites?
4. **Regras de negócio** — quais decisões, exceções, estados e erros governam o comportamento?
5. **Critérios e BDD** — os resultados são observáveis e inequívocos?
6. **Dependências, riscos e restrições** — o que pode impedir ou limitar a entrega?
7. **Estratégia de validação** — que evidência distingue sucesso de falha?
8. **Handoff e governança** — responsáveis, aprovações e próximos passos estão explícitos?

## Como funciona

O agente primeiro investiga os artefatos disponíveis. Em seguida separa:

- **fatos**, que ele pode encontrar;
- **decisões**, que pertencem aos responsáveis;
- **suposições**, que precisam ficar visíveis;
- **perguntas**, que podem ou não bloquear o handoff.

Depois aplica os oito gates, resolve apenas as decisões relevantes ao veredito, produz os artefatos e roda o validador estrutural.

```bash
python3 skills/dqm-readiness/scripts/dqm_gate.py validate docs/dqm/minha-demanda/readiness.json
python3 skills/dqm-readiness/scripts/dqm_gate.py report docs/dqm/minha-demanda/readiness.json \
  --output docs/dqm/minha-demanda/readiness.md
```

O validador verifica:

- presença dos oito gates;
- IDs únicos;
- status válidos;
- ações obrigatórias para ressalvas e bloqueios;
- responsável e evidência esperada;
- consistência entre achados e veredito.

Ele não decide se uma regra de negócio é boa. Julgamento de domínio continua humano; a máquina garante a integridade do contrato.

## Instalação

### Codex

Copie a pasta da skill para o diretório de skills do projeto:

```bash
mkdir -p .agents/skills
cp -R skills/dqm-readiness .agents/skills/dqm-readiness
```

Depois invoque:

```text
$dqm-readiness avalie se esta demanda está pronta para desenvolvimento
```

### Claude Code

```bash
mkdir -p .claude/skills
cp -R skills/dqm-readiness .claude/skills/dqm-readiness
```

### Outros agentes compatíveis com Agent Skills

Copie a pasta `skills/dqm-readiness` para o diretório de skills reconhecido pelo agente. A skill usa somente Markdown, JSON e Python padrão.

## Exemplo rápido

Veja [`examples/notificacao-vencimento`](examples/notificacao-vencimento). O exemplo mostra uma demanda aprovada com ressalva porque o responsável pelo monitoramento ainda não foi confirmado.

## Estrutura do repositório

```text
.
├── skills/dqm-readiness/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   ├── references/
│   ├── assets/
│   └── scripts/dqm_gate.py
├── docs/
│   ├── metodo.md
│   ├── arquitetura.md
│   ├── adocao.md
│   └── referencias-e-creditos.md
├── examples/
└── tests/
```

## O que pertence — e o que não pertence — ao DQM

O DQM confirma que existe clareza suficiente para começar. TDD, implementação, CI/CD, auditoria entre SPEC e código, operação e aprendizado pertencem ao ciclo posterior.

Essa fronteira permite compor o DQM com abordagens spec-driven sem criar um megaprocesso que tenta controlar toda a engenharia.

## Status do projeto

Esta é a primeira versão funcional do método. O núcleo, os artefatos e o validador estão prontos para pilotos. O próximo estágio é aplicar a skill em demandas reais, comparar os vereditos com os problemas encontrados durante a entrega e calibrar os gates com evidência.

## Licença

MIT. Consulte [`LICENSE`](LICENSE).
