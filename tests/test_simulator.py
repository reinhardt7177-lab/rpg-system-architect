from __future__ import annotations

import copy
import unittest

from simulator.balance_report import recommend
from simulator.combat_simulator import run_simulation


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


if __name__ == "__main__":
    unittest.main()
