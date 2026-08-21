from __future__ import annotations

import copy
import unittest

from simulator.balance_report import recommend
from simulator.combat_simulator import run_simulation
from simulator.economy_simulator import simulate_economy
from simulator.metrics import distribution
from simulator.monte_carlo import run_seed_sweep
from simulator.progression_simulator import simulate_progression


def fixture() -> dict:
    actor = {
        "id": "test-player",
        "name": "Test Player",
        "level": 1,
        "hp": 1000,
        "attack": 100,
        "defense": 50,
        "speed": 1.0,
        "crit_chance": 0.1,
        "crit_multiplier": 1.5,
        "hit_chance": 0.9,
        "damage_variance": 0.05,
        "skills": [
            {
                "id": "test-strike",
                "base_power": 10,
                "coefficient": 1.0,
                "cooldown_seconds": 1.0,
                "cast_seconds": 0.5,
                "priority": 1.0,
            }
        ],
    }
    enemy = copy.deepcopy(actor)
    enemy["id"] = "test-enemy"
    enemy["name"] = "Test Enemy"
    return {
        "schema_version": "1.0",
        "id": "test-encounter",
        "version": "1.0.0",
        "mode": "duel",
        "max_duration_seconds": 60,
        "defense_constant": 100,
        "teams": {"player": [actor], "enemy": [enemy]},
        "assumptions": ["Symmetric deterministic test fixture."],
    }


class SimulatorTests(unittest.TestCase):
    def test_seed_is_reproducible(self) -> None:
        first = run_simulation(fixture(), runs=50, seed=42)
        second = run_simulation(fixture(), runs=50, seed=42)
        self.assertEqual(first, second)

    def test_stronger_player_improves_win_rate(self) -> None:
        baseline = fixture()
        stronger = fixture()
        stronger["teams"]["player"][0]["attack"] *= 1.5
        base_report = run_simulation(baseline, runs=200, seed=9)
        strong_report = run_simulation(stronger, runs=200, seed=9)
        self.assertGreater(strong_report["player_win_rate"], base_report["player_win_rate"])

    def test_balance_report_direction(self) -> None:
        report = {
            "scenario_id": "test",
            "model_version": "test-model",
            "player_win_rate": 0.2,
            "limitations": [],
        }
        result = recommend(report, target_win_rate=0.55)
        self.assertEqual(result["status"], "harder-than-target")
        self.assertGreater(result["suggested_test_delta"], 0)

    def test_progression_totals_are_monotonic(self) -> None:
        config = {
            "id": "progression-test",
            "start_level": 1,
            "max_level": 4,
            "xp_curve": {"kind": "linear", "a": 100, "b": 0},
            "encounter": {"xp": 50, "cycle_seconds": 30},
            "assumptions": ["test"],
        }
        report = simulate_progression(config)
        cumulative = [row["cumulative_xp"] for row in report["levels"]]
        self.assertEqual(cumulative, sorted(cumulative))
        self.assertEqual(report["total_xp"], 600)

    def test_economy_afford_time_uses_net_rate(self) -> None:
        config = {
            "id": "economy-test",
            "sources": [{"id": "source", "amount_per_event": 100, "events_per_hour": 2}],
            "sinks": [{"id": "sink", "amount_per_event": 50, "events_per_hour": 1}],
            "target_purchases": [{"id": "item", "price": 300}],
            "assumptions": ["test"],
        }
        report = simulate_economy(config)
        self.assertEqual(report["net_per_hour"], 150)
        self.assertEqual(report["target_purchases"][0]["afford_hours_at_net_rate"], 2)

    def test_distribution_percentiles(self) -> None:
        report = distribution([1, 2, 3, 4, 5])
        self.assertEqual(report["p50"], 3)
        self.assertEqual(report["count"], 5)

    def test_seed_sweep_reports_total_runs(self) -> None:
        report = run_seed_sweep(fixture(), runs_per_seed=5, seeds=[1, 2])
        self.assertEqual(report["total_runs"], 10)
        self.assertEqual(report["player_win_rate_across_seeds"]["count"], 2)


if __name__ == "__main__":
    unittest.main()
