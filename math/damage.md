# Damage and output

## Starter pipeline

```text
Raw = BasePower + ScalingStat × Coefficient
Mitigation = Defense / (Defense + K)
PostDefense = Raw × (1 - Mitigation)
Critical = PostDefense × CritMultiplier       when a crit occurs
Resolved = max(DamageFloor, CriticalOrNormal)
```

Expected damage before random variance:

```text
ExpectedDamage
  = PostDefense
  × (1 + CritChance × (CritMultiplier - 1))
  × HitProbability
  × PositionalUptime
```

`K` has the same unit as `Defense`. At `Defense = K`, mitigation is 50%. This makes the tuning meaning explicit and avoids the hard immunity threshold of `Attack - Defense`.

## Output windows

```text
BurstDPS(window) = TotalResolvedDamageInsideWindow / window
SustainedDPS = TotalResolvedDamage / elapsed combat time
CycleDPS = ExpectedUseDamage / EffectiveCycleTime
```

Effective cycle time includes cooldown, cast/recovery commitment, charge recovery, resource regeneration, target access, and realistic misses.

## Required decisions

- additive versus multiplicative modifiers;
- ordering of vulnerability, resistance, armor penetration, and crit;
- rounding point and numeric precision;
- minimum/maximum damage;
- whether periodic damage can crit;
- snapshot versus dynamic stat evaluation;
- friendly fire and overkill handling.

## Tests

- defense zero and extremely high;
- crit chance 0%, 100%, and invalid input outside the accepted range;
- negative resistance if supported;
- simultaneous additive/multiplicative buffs;
- very small periodic ticks and rounding drift;
- invulnerability, shields, and damage floors.
