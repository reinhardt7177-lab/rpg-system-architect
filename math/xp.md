# Experience curves

Starter power curve:

```text
XPToNext(L) = A × L^B + C
```

Tune the player-facing time loop:

```text
EncountersPerLevel = XPToNext / ExpectedEncounterXP
LevelTime
  = EncountersPerLevel
  × (CombatTime + RecoveryTime + TravelTime + QueueTime)
```

## Reverse design

Given a target time per level:

```text
TargetEncounterXP
  = XPToNext
  × ExpectedEncounterCycleTime
  / TargetLevelTime
```

Quest XP, rested bonuses, party splits, failure rewards, and optional content must be included in a complete income model.

## Audit questions

- Are unlocks spaced by meaningful play decisions or only by elapsed time?
- Does time-to-level spike unexpectedly at tier transitions?
- Can group size or repeatable content create an unintended dominant farm?
- Does catch-up erase meaningful progression, or does absence create permanent exclusion?
- Are displayed XP values comprehensible at high level?
