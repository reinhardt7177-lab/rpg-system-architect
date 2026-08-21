# Simulation method

## Experiment declaration

Record:

```yaml
hypothesis: "Target players clear the encounter 50-60% of the time."
model_version: "starter-event-sim-0.1"
runs: 10000
seed: 42
policies: [novice, target, expert]
metrics:
  - player_win_rate
  - ttk_seconds
  - remaining_hp_ratio
  - timeout_rate
  - phase_reach_rate
```

## Distribution reporting

Always include sample size, mean where useful, median, p10, p90, and outlier/failure counts. For a binomial win rate, provide an uncertainty interval when comparing close variants.

## Sensitivity

Sweep high-leverage parameters independently before making broad changes:

- HP and defense;
- damage coefficients;
- cooldown/telegraph/recovery;
- hit/avoid/uptime probability;
- resource regeneration;
- phase thresholds;
- player-policy parameters.

If a small change to an uncertain parameter flips the recommendation, report the design as sensitivity-limited and prioritize telemetry/playtesting.

## Validity boundary

Monte Carlo repetitions reduce sampling noise. They do not solve missing navigation, coordination, recognition, animation, input latency, network, exploit, or human-learning behavior. State omissions next to results.
