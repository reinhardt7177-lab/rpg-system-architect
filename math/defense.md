# Defense and survivability

For the rational mitigation curve:

```text
Mitigation = Defense / (Defense + K)
DamageTakenMultiplier = K / (Defense + K)
EffectiveHP = HP / DamageTakenMultiplier
            = HP × (Defense + K) / K
```

This yields linear effective-health growth from defense while displayed mitigation has diminishing percentage returns.

## Multiple profiles

Do not publish one EHP value when the game has different physical, magical, elemental, true, stagger, shield, or percent-health damage rules. Report a vector or weighted profile:

```text
WeightedEHP^{-1} = Σ(profile_weight_i / EHP_i)
```

Weights must come from a named encounter mix or telemetry cohort.

## Survivability budget

Include:

- base HP and mitigation;
- shields and healing per cycle;
- avoidance/block probability;
- crowd-control resistance;
- mobility-driven uptime denial;
- death prevention and revive effects;
- opportunity cost of defensive actions.

Avoid double-counting conditional layers. A shield that is rarely available during the relevant burst window should use expected availability, not nominal value.
