# DPS and time to kill

```text
SkillExpectedDamage
  = ResolvedNonCritDamage
  × ExpectedCritMultiplier
  × HitProbability
  × TargetAvailability

RotationDPS = Σ SkillExpectedDamage / RotationDuration
TTK_approx = TargetEHP / EffectiveDPS
```

## Effective rotation duration

Include:

- cast, active, and recovery time;
- cooldown and charge recovery;
- resource generation or starvation;
- movement/target-swap downtime;
- forced mechanics and invulnerability;
- misses, interruption, and canceled commitment.

## Reverse design

```text
TargetEHP = TargetFightSeconds × ReferenceEffectiveDPS
RequiredDPS = TargetEHP / TargetFightSeconds
```

Use the approximation to seed values, then simulate phase thresholds, burst windows, healing, statuses, adds, and timeouts.

## Reporting

Report mean and median resolution time, p10/p90, timeout rate, win rate, winner remaining HP, phase exposure, and model limitations. Segment by novice/target/expert policy before making a difficulty claim.
