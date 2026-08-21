# Workflow

## Research → model → generate → simulate → audit → implement

1. **Research:** state the decision, check primary evidence, record limits and design implications.
2. **Model:** define targets, units, reference actors, equations, order of operations, and assumptions.
3. **Generate:** compose atlas primitives into schema-valid definitions with stable IDs.
4. **Simulate:** select player policies, runs, seed, metrics, and sensitivity sweeps.
5. **Audit:** inspect coherence, counterplay, readability, dominance, progression, economy, implementation, and evidence.
6. **Implement:** map definitions to engine data, runtime state, events, presentation, tests, and migrations.

## Change loop

```text
Baseline report
   ↓
Identify one high-leverage failure
   ↓
Create one-variable variant
   ↓
Same-seed comparison
   ↓
Additional seeds and policy profiles
   ↓
Human playtest and telemetry
   ↓
Accept, revise, or reject
```

Do not tune global HP or damage when the evidence points to one unreadable pattern. Do not tune one pattern when the simulator's player policy is the real defect.

## Review checklist

- Inputs are labeled as constraints, targets, evidence, assumptions, or derived values.
- YAML/JSON passes its declared schema.
- IDs and references resolve.
- Units and timing segments are explicit.
- Dangerous actions have counterplay and redundant cues.
- Reports include distributions and model limitations.
- Asset licenses are verified per source or left `unverified`.
- Implementation keeps gameplay truth separate from presentation.
