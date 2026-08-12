#!/usr/bin/env python3
"""Validate a DQM readiness JSON file and render its human report."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

GATE_IDS = [f"DQM-G{i:02d}" for i in range(1, 9)]
GATE_STATUSES = {"ADEQUADO", "RESSALVA", "BLOQUEIO", "NAO_APLICAVEL"}
VERDICTS = {"APROVADO", "APROVADO_COM_RESSALVAS", "BLOQUEADO", "EM_DESCOBERTA"}
VALIDATIONS = {"MECANICA", "VALIDACAO_MANUAL"}


def load(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValueError(f"arquivo não encontrado: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"JSON inválido na linha {exc.lineno}: {exc.msg}") from exc
    if not isinstance(data, dict):
        raise ValueError("a raiz deve ser um objeto JSON")
    return data


def expected_verdict(statuses: set[str], declared: str) -> str:
    if "BLOQUEIO" in statuses:
        return "BLOQUEADO"
    if declared == "EM_DESCOBERTA":
        return declared
    if "RESSALVA" in statuses:
        return "APROVADO_COM_RESSALVAS"
    return "APROVADO"


def validate(data: dict) -> list[str]:
    errors: list[str] = []
    required = ["schemaVersion", "demandId", "title", "verdict", "validation", "summary", "assessedAt", "gates", "nextStep"]
    for field in required:
        if field not in data or data[field] in (None, "", []):
            errors.append(f"campo obrigatório ausente ou vazio: {field}")

    verdict = data.get("verdict")
    if verdict not in VERDICTS:
        errors.append(f"verdict inválido: {verdict}")
    if data.get("validation") not in VALIDATIONS:
        errors.append(f"validation deve ser um de: {', '.join(sorted(VALIDATIONS))}")

    gates = data.get("gates", [])
    if not isinstance(gates, list):
        errors.append("gates deve ser uma lista")
        return errors

    seen: set[str] = set()
    statuses: set[str] = set()
    for index, gate in enumerate(gates, 1):
        label = f"gates[{index}]"
        if not isinstance(gate, dict):
            errors.append(f"{label} deve ser objeto")
            continue
        gate_id = gate.get("id")
        if gate_id in seen:
            errors.append(f"gate duplicado: {gate_id}")
        seen.add(gate_id)
        if gate_id not in GATE_IDS:
            errors.append(f"gate desconhecido: {gate_id}")
        status = gate.get("status")
        if status not in GATE_STATUSES:
            errors.append(f"{label}.status inválido: {status}")
        else:
            statuses.add(status)
        if not str(gate.get("name", "")).strip():
            errors.append(f"{label}.name é obrigatório")
        if not str(gate.get("reason", "")).strip():
            errors.append(f"{label}.reason é obrigatório")
        evidence = gate.get("evidence")
        if not isinstance(evidence, list):
            errors.append(f"{label}.evidence deve ser lista")
        actions = gate.get("actions")
        if not isinstance(actions, list):
            errors.append(f"{label}.actions deve ser lista")
            actions = []
        if status in {"RESSALVA", "BLOQUEIO"} and not actions:
            errors.append(f"{gate_id} com {status} exige ao menos uma ação")
        for action_index, action in enumerate(actions, 1):
            action_label = f"{label}.actions[{action_index}]"
            for field in ["id", "description", "owner", "expectedEvidence"]:
                if not str(action.get(field, "")).strip():
                    errors.append(f"{action_label}.{field} é obrigatório")

    missing = sorted(set(GATE_IDS) - seen)
    if missing:
        errors.append(f"gates ausentes: {', '.join(missing)}")

    if verdict in VERDICTS and not missing:
        calculated = expected_verdict(statuses, verdict)
        if verdict != calculated:
            errors.append(f"verdict inconsistente: declarado {verdict}, esperado {calculated}")
    return errors


def render(data: dict) -> str:
    lines = [
        f"# DQM Readiness — {data['demandId']} — {data['title']}",
        "",
        f"**Veredito:** {data['verdict']}",
        f"**Avaliado em:** {data['assessedAt']}",
        f"**Validação:** {data['validation']}",
        "",
        "## Resumo executivo",
        "",
        data["summary"],
        "",
        "## Gates",
        "",
        "| Gate | Nome | Status | Motivo |",
        "|---|---|---|---|",
    ]
    for gate in data["gates"]:
        reason = str(gate["reason"]).replace("|", "\\|").replace("\n", " ")
        lines.append(f"| {gate['id']} | {gate['name']} | {gate['status']} | {reason} |")

    actions = [action for gate in data["gates"] for action in gate.get("actions", [])]
    lines += ["", "## Ações", ""]
    if actions:
        lines += ["| ID | Ação | Responsável | Evidência esperada |", "|---|---|---|---|"]
        for action in actions:
            lines.append(f"| {action['id']} | {action['description']} | {action['owner']} | {action['expectedEvidence']} |")
    else:
        lines.append("Nenhuma.")

    lines += ["", "## Suposições", ""]
    assumptions = data.get("assumptions", [])
    if assumptions:
        for item in assumptions:
            lines.append(f"- **{item['id']} [{item['status']}]** {item['text']} — responsável: {item['owner']}")
    else:
        lines.append("Nenhuma.")

    lines += ["", "## Perguntas abertas", ""]
    questions = data.get("openQuestions", [])
    if questions:
        for item in questions:
            kind = "bloqueante" if item.get("blocking") else "não bloqueante"
            lines.append(f"- **{item['id']} ({kind})** {item['text']} — responsável: {item['owner']}")
    else:
        lines.append("Nenhuma.")

    lines += ["", "## Próximo passo", "", data["nextStep"], ""]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validador do DQM Readiness")
    sub = parser.add_subparsers(dest="command", required=True)
    validate_parser = sub.add_parser("validate", help="validar readiness.json")
    validate_parser.add_argument("input", type=Path)
    report_parser = sub.add_parser("report", help="validar e gerar readiness.md")
    report_parser.add_argument("input", type=Path)
    report_parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    try:
        data = load(args.input)
        errors = validate(data)
    except ValueError as exc:
        print(f"ERRO: {exc}", file=sys.stderr)
        return 2
    if errors:
        for error in errors:
            print(f"ERRO: {error}", file=sys.stderr)
        return 1

    print(f"OK: {data['demandId']} — {data['verdict']} — 8 gates válidos")
    if args.command == "report":
        output = args.output or args.input.with_suffix(".md")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(render(data), encoding="utf-8")
        print(f"Relatório: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
