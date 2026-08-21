"""Generate bounded, transparent tuning suggestions from a simulation report."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def recommend(report: dict[str, Any], target_win_rate: float, tolerance: float = 0.05) -> dict[str, Any]:
    actual = float(report["player_win_rate"])
    gap = target_win_rate - actual
    if abs(gap) <= tolerance:
        status = "within-target-band"
        suggestions = ["Keep numeric parameters stable and prioritize qualitative playtest findings."]
        suggested_delta = 0.0
    elif gap > 0:
        status = "harder-than-target"
        suggested_delta = min(0.15, max(0.03, abs(gap) * 0.5))
        suggestions = [
            "Inspect unavoidable damage, control overlap, and hit-chance assumptions first.",
            f"Test one variant with enemy HP or defense reduced by about {suggested_delta:.0%}.",
            "If failures are pattern-specific, increase telegraph or recovery before changing global stats.",
        ]
    else:
        status = "easier-than-target"
        suggested_delta = min(0.15, max(0.03, abs(gap) * 0.5))
        suggestions = [
            "Check for a dominant rotation, overly generous hit assumptions, or skipped mechanics.",
            f"Test one variant with enemy HP or defense increased by about {suggested_delta:.0%}.",
            "Prefer a clearer additional decision or pattern combination over unavoidable damage inflation.",
        ]

    return {
        "scenario_id": report["scenario_id"],
        "model_version": report["model_version"],
        "status": status,
        "actual_player_win_rate": actual,
        "target_player_win_rate": target_win_rate,
        "tolerance": tolerance,
        "suggested_test_delta": suggested_delta,
        "suggestions": suggestions,
        "required_follow_up": [
            "Change one high-leverage parameter at a time.",
            "Re-run with the same seed and run count, then with additional seeds.",
            "Validate telegraph readability, counterplay, and enjoyment with human playtests.",
        ],
        "limitations": report.get("limitations", []),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", help="Simulation report JSON")
    parser.add_argument("--target-win-rate", type=float, required=True)
    parser.add_argument("--tolerance", type=float, default=0.05)
    parser.add_argument("--output", help="Optional recommendation JSON path")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if not 0 <= args.target_win_rate <= 1:
        raise ValueError("target win rate must be between 0 and 1")
    if not 0 <= args.tolerance <= 1:
        raise ValueError("tolerance must be between 0 and 1")
    report = json.loads(Path(args.report).read_text(encoding="utf-8"))
    result = recommend(report, args.target_win_rate, args.tolerance)
    rendered = json.dumps(result, indent=2, ensure_ascii=False)
    if args.output:
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
