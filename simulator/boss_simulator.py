"""Boss-focused wrapper around the starter combat simulator."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from simulator.combat_simulator import load_scenario, run_simulation


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", help="Path to an encounter JSON file")
    parser.add_argument("--runs", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", help="Optional report JSON path")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    scenario = load_scenario(args.scenario)
    phase_count = sum(len(actor.get("phases", [])) for actor in scenario["teams"]["enemy"])
    if phase_count == 0:
        raise ValueError("boss simulation requires at least one enemy phase")
    report = run_simulation(scenario, args.runs, args.seed)
    report["report_type"] = "boss-balance"
    report["boss_audit_reminder"] = (
        "Phase reach rates are exposure metrics; pattern fairness still requires trace review and playtests."
    )
    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    if args.output:
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
