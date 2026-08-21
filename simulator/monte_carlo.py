"""Run a combat scenario across multiple seeds and summarize stability."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from simulator.combat_simulator import load_scenario, run_simulation
from simulator.metrics import distribution


def run_seed_sweep(
    scenario: dict[str, Any], runs_per_seed: int, seeds: list[int]
) -> dict[str, Any]:
    if not seeds:
        raise ValueError("at least one seed is required")
    reports = [run_simulation(scenario, runs_per_seed, seed) for seed in seeds]
    return {
        "scenario_id": scenario["id"],
        "model_version": reports[0]["model_version"],
        "runs_per_seed": runs_per_seed,
        "seeds": seeds,
        "total_runs": runs_per_seed * len(seeds),
        "player_win_rate_across_seeds": distribution(
            [report["player_win_rate"] for report in reports]
        ),
        "median_ttk_across_seeds": distribution(
            [report["ttk_p50_seconds"] for report in reports if report["ttk_p50_seconds"]]
        ),
        "reports": reports,
        "interpretation": (
            "Across-seed spread estimates simulation stability only; it does not cover player-model error."
        ),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario")
    parser.add_argument("--runs-per-seed", type=int, default=1000)
    parser.add_argument("--seeds", default="1,2,3,4,5")
    parser.add_argument("--output")
    args = parser.parse_args(argv)
    seeds = [int(value.strip()) for value in args.seeds.split(",") if value.strip()]
    report = run_seed_sweep(load_scenario(args.scenario), args.runs_per_seed, seeds)
    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    if args.output:
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
