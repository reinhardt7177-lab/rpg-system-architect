# Critical hits

For crit chance `C` and crit multiplier `M`:

```text
ExpectedCritMultiplier = (1 - C) × 1 + C × M
                       = 1 + C × (M - 1)
ExpectedDamage = NonCritDamage × ExpectedCritMultiplier
```

## Budget questions

- Is crit allowed for direct, periodic, healing, shield, and pet effects?
- Is chance snapshotted at cast, spawn, or impact?
- Do guaranteed crits consume/override chance bonuses?
- How do crit damage, vulnerability, and other multipliers order?
- Are chance and multiplier capped, and are displayed values pre- or post-cap?

## Distribution risk

Equal expected damage can produce very different burst variance. Report probability of lethal bursts and short-window percentiles when crits can decide PvP, hard encounters, or resource recovery.

Avoid balancing a rotation only around expected crit output when failure/success thresholds occur inside a few trials.
