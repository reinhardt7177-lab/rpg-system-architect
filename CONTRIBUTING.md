# Contributing

Contributions are welcome as focused pull requests.

## Content rules

- Keep facts, assumptions, design targets, and derived numbers distinct.
- Add a stable `id` and `version` to reusable data.
- Explain counterplay and telegraph requirements for damaging patterns.
- Do not vendor third-party art or papers without explicit redistribution rights.
- Prefer primary sources in `research/` and record the access date.
- Add or update a JSON Schema when introducing a new contract field.
- Include a deterministic test case for simulator changes.

## Local checks

```bash
python -m unittest discover -s tests -v
python -m simulator.combat_simulator examples/encounters/fire-golem.json --runs 100 --seed 42
```

Generated reports should state the seed, run count, model version, and known omissions.
