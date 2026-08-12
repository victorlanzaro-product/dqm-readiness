# Contribuindo

Contribuições devem preservar a fronteira do método: o DQM Readiness termina no handoff para desenvolvimento.

Antes de propor um novo gate ou regra bloqueante:

1. apresentar o problema real observado;
2. mostrar por que os gates existentes não o detectam;
3. explicar a ação esperada do agente;
4. adicionar ou atualizar exemplo;
5. adicionar teste quando houver mudança mecânica.

Evitar controles baseados somente em preferência. Regras organizacionais específicas devem ser configuráveis ou documentadas como extensão, não impostas no núcleo.

Para validar:

```bash
python3 -m unittest discover -s tests -v
python3 skills/dqm-readiness/scripts/dqm_gate.py validate examples/notificacao-vencimento/readiness.json
```
