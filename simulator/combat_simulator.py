"""Seeded event-based RPG combat simulator.

The model is intentionally small. Hit chance stands in for positioning, reaction,
telegraph recognition, and target access. It is useful for first-pass sensitivity
analysis, not for certifying player-facing fairness.
"""

from __future__ import annotations

import argparse
import copy
import json
import math
import random
import statistics
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from simulator import MODEL_VERSION


@dataclass(frozen=True)
class Skill:
    id: str
    base_power: float
    coefficient: float
    cooldown_seconds: float
    cast_seconds: float
    priority: float
    hit_chance: float | None = None


@dataclass(frozen=True)
class Phase:
    id: str
    starts_at_hp_ratio: float
    damage_multiplier: float
    speed_multiplier: float


@dataclass(frozen=True)
class Actor:
    id: str
    name: str
    level: int
    hp: float
    attack: float
    defense: float
    speed: float
    crit_chance: float
    crit_multiplier: float
    hit_chance: float
    damage_variance: float
    skills: tuple[Skill, ...]
    phases: tuple[Phase, ...] = ()

    @classmethod
    def from_dict(cls, value: dict[str, Any]) -> Actor:
        skills = tuple(Skill(**skill) for skill in value["skills"])
        phases = tuple(Phase(**phase) for phase in value.get("phases", []))
        fields = {key: item for key, item in value.items() if key not in {"skills", "phases"}}
        return cls(skills=skills, phases=phases, **fields)


@dataclass
class Combatant:
    actor: Actor
    team: str
    current_hp: float
    next_action_at: float = 0.0
    cooldown_ready_at: dict[str, float] = field(default_factory=dict)
    reached_phases: set[str] = field(default_factory=set)

    @property
    def alive(self) -> bool:
        return self.current_hp > 0

    @property
    def hp_ratio(self) -> float:
        return max(0.0, self.current_hp) / self.actor.hp

    def current_phase(self) -> Phase:
        if not self.actor.phases:
            return Phase("base", 1.0, 1.0, 1.0)
        ordered = sorted(self.actor.phases, key=lambda phase: phase.starts_at_hp_ratio, reverse=True)
        selected = ordered[0]
        for phase in ordered:
            if self.hp_ratio <= phase.starts_at_hp_ratio:
                selected = phase
        self.reached_phases.add(selected.id)
        return selected


def _percentile(values: list[float], percentile: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    index = (len(ordered) - 1) * percentile
    lower = math.floor(index)
    upper = math.ceil(index)
    if lower == upper:
        return ordered[lower]
    fraction = index - lower
    return ordered[lower] * (1 - fraction) + ordered[upper] * fraction


def _living(combatants: list[Combatant], team: str) -> list[Combatant]:
    return [combatant for combatant in combatants if combatant.team == team and combatant.alive]


def _select_skill(combatant: Combatant, now: float) -> tuple[Skill | None, float]:
    available = [
        skill
        for skill in combatant.actor.skills
        if combatant.cooldown_ready_at.get(skill.id, 0.0) <= now + 1e-9
    ]
    if available:
        return max(available, key=lambda skill: (skill.priority, skill.coefficient)), now
    next_ready = min(combatant.cooldown_ready_at.get(skill.id, 0.0) for skill in combatant.actor.skills)
    return None, next_ready


def _resolve_damage(
    attacker: Combatant,
    target: Combatant,
    skill: Skill,
    defense_constant: float,
    rng: random.Random,
) -> float:
    hit_chance = attacker.actor.hit_chance if skill.hit_chance is None else skill.hit_chance
    if rng.random() > hit_chance:
        return 0.0

    raw = skill.base_power + attacker.actor.attack * skill.coefficient
    mitigation = target.actor.defense / (target.actor.defense + defense_constant)
    damage = raw * (1 - mitigation)
    damage *= attacker.current_phase().damage_multiplier

    variance = attacker.actor.damage_variance
    damage *= rng.uniform(1 - variance, 1 + variance)
    if rng.random() < attacker.actor.crit_chance:
        damage *= attacker.actor.crit_multiplier
    return max(0.0, damage)


def simulate_once(scenario: dict[str, Any], rng: random.Random) -> dict[str, Any]:
    actors: list[Combatant] = []
    for team in ("player", "enemy"):
        for actor_data in scenario["teams"][team]:
            actor = Actor.from_dict(copy.deepcopy(actor_data))
            actors.append(Combatant(actor=actor, team=team, current_hp=actor.hp))

    now = 0.0
    max_duration = float(scenario["max_duration_seconds"])
    defense_constant = float(scenario["defense_constant"])
    damage_by_skill: dict[str, float] = {}
    skill_uses: dict[str, int] = {}
    death_causes: list[str] = []

    while _living(actors, "player") and _living(actors, "enemy") and now < max_duration:
        active = min(
            (combatant for combatant in actors if combatant.alive),
            key=lambda combatant: combatant.next_action_at,
        )
        now = active.next_action_at
        if now >= max_duration:
            break

        skill, ready_at = _select_skill(active, now)
        if skill is None:
            active.next_action_at = max(now + 0.001, ready_at)
            continue

        target_team = "enemy" if active.team == "player" else "player"
        targets = _living(actors, target_team)
        if not targets:
            break
        target = min(targets, key=lambda combatant: (combatant.hp_ratio, combatant.actor.id))

        skill_key = f"{active.team}:{active.actor.id}:{skill.id}"
        skill_uses[skill_key] = skill_uses.get(skill_key, 0) + 1
        damage = _resolve_damage(active, target, skill, defense_constant, rng)
        damage_by_skill[skill_key] = damage_by_skill.get(skill_key, 0.0) + damage
        target_was_alive = target.alive
        target.current_hp = max(0.0, target.current_hp - damage)
        if target_was_alive and not target.alive:
            death_causes.append(skill_key)
        active.cooldown_ready_at[skill.id] = now + skill.cooldown_seconds

        phase = active.current_phase()
        action_time = max(0.05, skill.cast_seconds / (active.actor.speed * phase.speed_multiplier))
        active.next_action_at = now + action_time

    players = _living(actors, "player")
    enemies = _living(actors, "enemy")
    if players and not enemies:
        winner = "player"
    elif enemies and not players:
        winner = "enemy"
    else:
        winner = "timeout"

    winners = players if winner == "player" else enemies if winner == "enemy" else []
    remaining_ratio = (
        sum(combatant.hp_ratio for combatant in winners) / len(winners) if winners else 0.0
    )
    reached: dict[str, list[str]] = {
        combatant.actor.id: sorted(combatant.reached_phases) for combatant in actors
    }
    return {
        "winner": winner,
        "duration_seconds": min(now, max_duration),
        "winner_remaining_hp_ratio": remaining_ratio,
        "reached_phases": reached,
        "damage_by_skill": damage_by_skill,
        "skill_uses": skill_uses,
        "death_causes": death_causes,
    }


def run_simulation(scenario: dict[str, Any], runs: int, seed: int) -> dict[str, Any]:
    if runs < 1:
        raise ValueError("runs must be at least 1")
    rng = random.Random(seed)
    results = [simulate_once(scenario, rng) for _ in range(runs)]
    completed = [result["duration_seconds"] for result in results if result["winner"] != "timeout"]
    winning_ratios = [
        result["winner_remaining_hp_ratio"]
        for result in results
        if result["winner"] != "timeout"
    ]
    player_wins = sum(result["winner"] == "player" for result in results)
    enemy_wins = sum(result["winner"] == "enemy" for result in results)
    timeouts = sum(result["winner"] == "timeout" for result in results)

    enemy_phase_counts: dict[str, int] = {}
    damage_totals: dict[str, float] = {}
    usage_totals: dict[str, int] = {}
    death_totals: dict[str, int] = {}
    enemy_ids = {actor["id"] for actor in scenario["teams"]["enemy"]}
    for result in results:
        for key, value in result["damage_by_skill"].items():
            damage_totals[key] = damage_totals.get(key, 0.0) + value
        for key, value in result["skill_uses"].items():
            usage_totals[key] = usage_totals.get(key, 0) + value
        for key in result["death_causes"]:
            death_totals[key] = death_totals.get(key, 0) + 1
        for actor_id, phases in result["reached_phases"].items():
            if actor_id in enemy_ids:
                for phase in phases:
                    key = f"{actor_id}:{phase}"
                    enemy_phase_counts[key] = enemy_phase_counts.get(key, 0) + 1

    return {
        "scenario_id": scenario["id"],
        "scenario_version": scenario["version"],
        "model_version": MODEL_VERSION,
        "runs": runs,
        "seed": seed,
        "player_win_rate": player_wins / runs,
        "enemy_win_rate": enemy_wins / runs,
        "timeout_rate": timeouts / runs,
        "ttk_mean_seconds": statistics.fmean(completed) if completed else None,
        "ttk_p10_seconds": _percentile(completed, 0.10),
        "ttk_p50_seconds": _percentile(completed, 0.50),
        "ttk_p90_seconds": _percentile(completed, 0.90),
        "winner_remaining_hp_mean_ratio": statistics.fmean(winning_ratios)
        if winning_ratios
        else None,
        "enemy_phase_reach_rates": {
            phase: count / runs for phase, count in sorted(enemy_phase_counts.items())
        },
        "damage_by_skill_mean_per_run": {
            key: value / runs for key, value in sorted(damage_totals.items())
        },
        "skill_uses_mean_per_run": {
            key: value / runs for key, value in sorted(usage_totals.items())
        },
        "death_share_by_source_skill": {
            key: value / runs for key, value in sorted(death_totals.items())
        },
        "resource_starvation_rate": None,
        "assumptions": scenario["assumptions"],
        "limitations": [
            "Hit chance is a proxy for positioning, reaction, avoidance, and target access.",
            "The model omits navigation, resources, statuses, healing, threat, adds, and invulnerability.",
            "Actors use a fixed highest-priority available-skill policy.",
            "Resource starvation is not available because the starter encounter schema has no runtime resource loop.",
            "Simulation results require human playtesting for readability, fairness, and enjoyment.",
        ],
    }


def load_scenario(path: str | Path) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", help="Path to an encounter JSON file")
    parser.add_argument("--runs", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", help="Optional report JSON path")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    report = run_simulation(load_scenario(args.scenario), args.runs, args.seed)
    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    if args.output:
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
