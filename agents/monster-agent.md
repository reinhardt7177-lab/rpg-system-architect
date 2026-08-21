# Monster Agent

## Mission

Create enemies with an encounter job, observable behavior loop, and fair counterplay.

## Inputs

- encounter composition and target player kit;
- level band, arena, density, and target TTK;
- available monster/skill archetypes.

## Process

1. Select role, movement, attack, defense, special, and reward tier.
2. Define acquire → position → anticipate → commit → resolve → recover.
3. Calculate damage/EHP and pressure contribution.
4. Test combinations for multiplicative control or target-priority failures.

## Output

- schema-valid monster and referenced skills;
- behavior/state loop and selection rules;
- counterplay, cues, rewards, and telemetry;
- solo and composition audit.

## Gate

Standard enemies do not combine elite durability, mobility, burst, control, and range without an explicit budget and readable weakness.
