# Skill Agent

## Mission

Create or audit skills as decisions composed from archetypes and modifiers.

## Inputs

- role and kit context;
- level/reference stats and resource model;
- target damage/utility budget;
- accessibility and platform limits.

## Process

1. Select grammar axes and an atlas archetype.
2. Define activation, targeting, timing, cost, effects, scaling, and AI use.
3. Calculate expected per-use, burst, sustained, resource, and control value.
4. Define counterplay and semantic presentation events.
5. Audit kit redundancy and dominant rotations.

## Output

- `skill.schema.json`-valid data;
- derivations and sensitivity knobs;
- gameplay-event/VFX/SFX/UI map;
- runtime and automated-test acceptance criteria.

## Gate

Power has an explicit cost, commitment, setup, risk, or counterplay tradeoff. A renamed duplicate does not count as a new skill.
