"""Deterministic XP and time-to-level progression calculator."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any


def xp_to_next(level: int, curve: dict[str, Any]) -> float:
    kind = curve["kind"]
    if kind == "linear":
        return curve["a"] * level + curve.get("b", 0)
    if kind == "polynomial":
        return curve["a"] * level ** curve["exponent"] + curve.get("c", 0)
    if kind == "exponential":
        return curve["a"] * curve["ratio"] ** (level - 1)
    raise ValueError(f"unsupported XP curve: {kind}")


def simulate_progression(config: dict[str, Any]) -> dict[str, Any]:
    start = int(config["start_level"])
    maximum = int(config["max_level"])
    if start < 1 or maximum <= start:
        raise ValueError("max_level must be greater than start_level >= 1")
    encounter_xp = float(config["encounter"]["xp"])
    cycle_seconds = float(config["encounter"]["cycle_seconds"])
    if encounter_xp <= 0 or cycle_seconds <= 0:
        raise ValueError("encounter xp and cycle_seconds must be positive")

    cumulative_xp = 0.0
    cumulative_seconds = 0.0
    rows = []
    for level in range(start, maximum):
        required = max(0.0, xp_to_next(level, config["xp_curve"]))
        encounters = math.ceil(required / encounter_xp)
        level_seconds = encounters * cycle_seconds
        cumulative_xp += required
        cumulative_seconds += level_seconds
        rows.append(
            {
                "level": level,
                "xp_to_next": required,
                "encounters_to_next": encounters,
                "minutes_to_next": level_seconds / 60,
                "cumulative_xp": cumulative_xp,
                "cumulative_hours": cumulative_seconds / 3600,
            }
        )

    return {
        "scenario_id": config["id"],
        "model_version": "progression-curve-0.1.0",
        "levels": rows,
        "total_xp": cumulative_xp,
        "total_hours": cumulative_seconds / 3600,
        "assumptions": config["assumptions"],
        "limitations": [
            "Uses one expected encounter reward and cycle time per level.",
            "Omits quests, failure, rested bonuses, party sharing, travel variation, and player churn.",
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config")
    parser.add_argument("--output")
    args = parser.parse_args(argv)
    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    rendered = json.dumps(simulate_progression(config), indent=2, ensure_ascii=False)
    if args.output:
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
