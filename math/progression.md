# Progression and power curves

Separate vertical power, horizontal options, mastery, and access.

Common starter functions:

```text
Linear:       Stat(L) = Base + Growth × (L - 1)
Power:        Stat(L) = Base × L^Exponent
Exponential:  Stat(L) = Base × GrowthFactor^(L - 1)
Piecewise:    Stat(L) = CurveForTier(tier(L))
```

Use the simplest curve that produces the target experience. Piecewise curves need continuity checks at tier boundaries.

## Relative power

Raw stat growth is less informative than combat ratios:

```text
OffensiveRatio(L) = PlayerEffectiveDPS(L) / EnemyEHP(L)
DefensiveRatio(L) = PlayerEHP(L) / EnemyEffectiveDPS(L)
```

Track these ratios by intended content band and gear percentile. If both rise automatically, old content may become trivial faster than intended; if both fall, leveling can make the player feel weaker.

## Power budget

For an item or upgrade, compare its effect on:

- sustained output;
- burst output;
- EHP by damage profile;
- resource cycle;
- mobility/control access;
- build-enabling thresholds;
- economy and replacement time.
