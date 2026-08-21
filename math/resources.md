# Resources

For a steady-state first pass:

```text
NetResourceRate = GenerationPerSecond - ConsumptionPerSecond
TimeToStarve = StartingResource / abs(NetResourceRate)   when NetResourceRate < 0
RecoveryTime = MissingResource / NetGenerationRate       when NetGenerationRate > 0
```

## Full cycle

Account for:

- starting/max resource;
- passive regeneration and regeneration delay;
- basic-action generation;
- skill costs and refunds;
- conditional/on-hit/on-crit generation;
- overcap waste;
- downtime generation;
- conversion, health cost, and external support.

## Audit

- Does the intended rotation sustain at target hit/uptime probability?
- Does a miss cause disproportionate resource failure?
- Is overcap common enough to erase generator decisions?
- Can burst and sustain coexist without tradeoff?
- Does downtime refill resources so fully that resource design disappears in boss encounters?

Simulation should report starvation rate, time starved, overcap waste, skill denials, and end-of-encounter resource distribution.
