#!/usr/bin/env python3
"""Materialize ACO 1.1.1 native method cards from reviewed source and ACO methods.

The card status is 'active' (available as a reference procedure), not
'validated' (which would require ACO's separate promotion benchmark).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPECS = (
    ("engineering", "aco-code-foundations", "ACO-ENGINEERING-METHODS.md", "https://github.com/ryanthedev/code-foundations", "ca30ba90ebd3b44017365ad4d91938dd675808f9"),
    ("interface", "aco-interface-skills", "ACO-INTERFACE-METHODS.md", "https://github.com/jakubkrehel/skills", "8b254eb75dadf3615a6abce87aed28e1b6e4d77c"),
)


def build() -> None:
    registry_path = ROOT / "registry/skills.json"
    registry = json.loads(registry_path.read_text())
    # Update this integration's own cards without disturbing other registry entries.
    registry["skills"] = [row for row in registry["skills"] if row.get("pack") != "aco-111"]
    rows = []
    for family, folder, methods_file, repo, commit in SPECS:
        base = ROOT / "skills" / folder
        text = (base / "references" / methods_file).read_text()
        entries = re.findall(r"^\d+\. \*\*(.+?) \(`([a-z0-9-]+)`\)\*\* — (.+)$", text, re.M)
        source_names = {p.parent.name for p in (base / "upstream/skills").glob("*/SKILL.md")}
        selected_names = [name for _, name, _ in entries]
        if len(entries) != len(source_names) or set(selected_names) != source_names:
            raise ValueError(f"Method coverage mismatch: {family}")
        for title, name, summary in entries:
            src = base / "upstream/skills" / name / "SKILL.md"
            source = src.read_text()
            match = re.search(r"^description:\s*(.+)$", source, re.M)
            description = match.group(1).strip(" '\"") if match else summary
            # Native ACO method is authoritative; upstream source extends details.
            steps = [s.strip() for s in re.split(r"(?<=[.;])\s+(?=[A-ZÀ-ÖØ-Þ])", summary) if s.strip()]
            sid = f"{family}.{name.replace('-', '_')}"
            path = f"skillpacks/aco-111/{family}_{name}.json"
            keywords = set(re.findall(r"[a-zA-Z][a-zA-Z0-9-]{2,}", description.lower()))
            keywords.update(name.split("-"))
            keywords.update(("software", "engineering", "code") if family == "engineering" else ("interface", "ui", "design"))
            tags = sorted(keywords)[:36]
            body = {
                "skill_id": sid,
                "title": title,
                "version": "1.1.1",
                "status": "active",
                "source_status": "verified_primary",
                "inputs": ["authorized task brief and existing project evidence", "applicable constraints and real host capabilities"],
                "method": steps,
                "when_to_use": [description, f"Use the {family} procedure for matching task symptoms."],
                "output_contract": {"must_include": ["result", "evidence", "verification", "limitations"], "type": "aco_task_method"},
                "sources": [{"url": f"{repo}/blob/{commit}/skills/{name}/SKILL.md", "reuse": "MIT_attributed_reference"}],
                "method_ref": f"skills/{folder}/references/{methods_file}",
                "source_ref": f"skills/{folder}/upstream/skills/{name}/SKILL.md",
                "verification": {"level": "structural_and_source_review", "behavioral_benchmark": "not_yet_validated", "production_certified": False},
            }
            dest = ROOT / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(json.dumps(body, ensure_ascii=False, indent=2) + "\n")
            rows.append({
                "skill_id": sid,
                "title": title,
                "version": "1.1.1",
                "status": "active",
                "pack": "aco-111",
                "tags": tags,
                "summary": description,
                "quality": 0.7,
                "token_estimate": max(140, len(summary.split()) * 8),
                "body_path": path,
            })
    registry["skills"].extend(rows)
    registry_path.write_text(json.dumps(registry, ensure_ascii=False, indent=2) + "\n")
    print(f"Registered {len(rows)} source-reviewed ACO 1.1.1 methods (not benchmark-validated)")


if __name__ == "__main__":
    build()
