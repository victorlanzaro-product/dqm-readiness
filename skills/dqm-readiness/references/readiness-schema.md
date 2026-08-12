# Formato de readiness.json

Usar JSON UTF-8. O arquivo é o estado canônico do gate.

```json
{
  "schemaVersion": "1.0",
  "demandId": "DEM-001",
  "title": "Título da demanda",
  "verdict": "BLOQUEADO",
  "validation": "MECANICA",
  "summary": "Resumo curto do motivo do veredito.",
  "assessedAt": "2026-08-12",
  "assessors": ["Produto", "Engenharia", "QA"],
  "gates": [
    {
      "id": "DQM-G01",
      "name": "Problema e valor",
      "status": "ADEQUADO",
      "evidence": ["docs/demand.md#problema"],
      "reason": "Problema e resultado estão explícitos.",
      "actions": []
    },
    {
      "id": "DQM-G04",
      "name": "Regras de negócio",
      "status": "BLOQUEIO",
      "evidence": [],
      "reason": "A política de reembolso não foi decidida.",
      "actions": [
        {
          "id": "ACT-001",
          "description": "Definir a política de reembolso.",
          "owner": "Produto",
          "expectedEvidence": "Regra BR-003 aprovada",
          "due": null
        }
      ]
    }
  ],
  "assumptions": [
    {"id": "ASM-001", "text": "...", "status": "ABERTA", "owner": "Produto"}
  ],
  "openQuestions": [
    {"id": "Q-001", "text": "...", "blocking": true, "owner": "Produto"}
  ],
  "nextStep": "Resolver ACT-001 e reavaliar DQM-G04."
}
```

Incluir exatamente uma entrada para cada gate de `DQM-G01` a `DQM-G08`. Uma ressalva ou bloqueio exige ao menos uma ação com responsável e evidência esperada.
