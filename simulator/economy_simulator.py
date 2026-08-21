"""Deterministic currency source/sink and afford-time calculator."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def _hourly_total(entries: list[dict[str, Any]]) -> tuple[float, dict[str, float]]:
    breakdown = {
        entry["id"]: float(entry["amount_per_event"]) * float(entry["events_per_hour"])
        for entry in entries
    }
    return sum(breakdown.values()), breakdown


def simulate_economy(config: dict[str, Any]) -> dict[str, Any]:
    source_total, source_breakdown = _hourly_total(config["sources"])
    sink_total, sink_breakdown = _hourly_total(config["sinks"])
    net_rate = source_total - sink_total
    purchases = []
    for purchase in config["target_purchases"]:
        afford_hours = float(purchase["price"]) / net_rate if net_rate > 0 else None
        purchases.append({**purchase, "afford_hours_at_net_rate": afford_hours})
    return {
        "scenario_id": config["id"],
        "model_version": "economy-flow-0.1.0",
        "source_per_hour": source_total,
        "sink_per_hour": sink_total,
        "net_per_hour": net_rate,
        "source_breakdown": source_breakdown,
        "sink_breakdown": sink_breakdown,
        "target_purchases": purchases,
        "status": "net-positive" if net_rate > 0 else "non-positive-net",
        "assumptions": config["assumptions"],
        "limitations": [
            "Uses expected hourly rates, not distributions or player cohorts.",
            "Omits inventory, trading, price elasticity, hoarding, inflation, and item destruction.",
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config")
    parser.add_argument("--output")
    args = parser.parse_args(argv)
    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    rendered = json.dumps(simulate_economy(config), indent=2, ensure_ascii=False)
    if args.output:
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
