# Quickstart

## Agent use

1. Load `SYSTEM.md` as the project/system instruction.
2. Provide the relevant `schemas/`, `atlas/`, and `math/` files as context.
3. Start with a prompt from `prompts/` or `examples/prompts/`.
4. Validate generated YAML before implementation.

Minimal boss brief:

```text
/boss
Level 30 fire golem; solo action RPG; hard; 4-minute target;
three phases; web/mobile. Produce assumptions, schema-valid data,
math, counterplay, presentation routing, simulation plan, and audit.
```

## Local validation

```bash
python -m pip install -e ".[validation,dev]"
python -m simulator.validate templates/boss.yaml schemas/boss.schema.json
python -m unittest discover -s tests -v
```

## Simulation

```bash
python -m simulator.boss_simulator examples/encounters/fire-golem.json --runs 1000 --seed 42
python -m simulator.progression_simulator examples/progression/basic-progression.json
python -m simulator.economy_simulator examples/economy/basic-economy.json
```

Never interpret the starter combat model as a substitute for animation, input, navigation, device, network, accessibility, or human-learning tests.
