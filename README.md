# RPG System Architect

RPG System Architect is a reusable, data-first agent kit for designing, generating, simulating, and auditing RPG systems. It turns short design briefs into explicit character, skill, monster, boss, encounter, balance, and presentation specifications that can be implemented in Unity, Unreal Engine, Godot, or a custom engine.

The project treats content as composable grammar instead of a list of names:

```text
Skill = Trigger × Delivery × Target × Shape × Effect × Element
        × Timing × Cost × Modifier × Feedback

Boss = Archetype × Phase × Pattern × Mechanic × Telegraph
       × Reaction Window × Enrage × Reward
```

The main agent instruction is [`SYSTEM.md`](SYSTEM.md). The rest of the repository supplies the contracts, formulas, reference atlases, templates, and executable checks the agent needs to produce useful work.

## What is included

```text
SYSTEM.md                  Agent operating contract
research/                  Source registry and evidence policy
math/                      Balance formulas and calibration notes
atlas/                     Reusable content primitives plus verified asset-source catalogs
schemas/                   JSON Schema contracts for generated content
simulator/                 Seeded Monte Carlo combat prototype and balance report
templates/                 Copy-ready YAML authoring templates
examples/                  Prompt recipes, encounters, and expected reports
agents/                    Scoped research/design/content/balance specialist contracts
prompts/                   Copy-ready slash-command task recipes
docs/                      Architecture, workflow, Unity asset integration, quickstart, roadmap
tests/                     Determinism and balance-report checks
```

This is a starter laboratory, not a claim that one universal formula fits every RPG. Every number is a tunable prior. The intended loop is **brief → assumptions → data → simulation → audit → implementation spec**.

## Quick start

### 1. Use the agent

Give `SYSTEM.md` to an agent as its system/project instruction, then use one of the prompts in [`examples/prompts/`](examples/prompts/).

Example:

```text
/boss
Level 30 fire golem for a solo action RPG.
Target fight length: 4 minutes. Difficulty: hard. Three phases.
Generate the boss, skills, telegraphs, VFX routing, rewards, assumptions,
and a simulation plan. Return schema-valid YAML.
```

### 2. Run the starter simulator

Python 3.11+ is recommended; the simulator itself uses only the standard library.

```bash
python -m simulator.combat_simulator examples/encounters/fire-golem.json --runs 1000 --seed 42
python -m simulator.boss_simulator examples/encounters/fire-golem.json --runs 1000 --seed 42
python -m simulator.balance_report examples/outputs/fire-golem-simulation.json --target-win-rate 0.55
```

### 3. Validate authored data

Optional validation dependencies are declared in `pyproject.toml`.

```bash
python -m pip install -e ".[validation,dev]"
python -m simulator.validate templates/skill.yaml schemas/skill.schema.json
python -m simulator.validate templates/asset-record.yaml schemas/asset-record.schema.json
python -m unittest discover -s tests -v
```

## Agent workflow

```text
Research ─┐
Design ───┼─> Generator ─> Balance Lab ─> Simulation ─> Audit ─> Engine Spec
Atlas ────┘
```

The agent must:

1. Separate facts, design targets, assumptions, and derived values.
2. Prefer reverse design from target TTK, win rate, pacing, and progression time.
3. Produce schema-valid data before prose-heavy implementation advice.
4. Keep gameplay events separate from presentation routing.
5. Report uncertainty and simulator limitations instead of hiding them.

## v1 capability coverage

| Area | Included starter content |
|---|---|
| Skill design | 40 archetypes plus modifiers, targeting, elements, and statuses |
| Enemy design | 20 monster archetypes and encounter-composition patterns |
| Boss design | 30 boss patterns, reusable mechanics, phases, telegraphs, counterplay |
| Presentation | VFX/SFX/animation grammars, semantic routing, accessibility, performance tiers |
| Asset production | Unity 2D/2.5D/3D source report, rights-aware intake schema, import/readability gates |
| Data contracts | character, class, skill, status, monster, boss, encounter, item, loot table, asset record |
| Balance lab | combat/boss Monte Carlo, multi-seed sweep, progression and economy starters |
| Research | 20+ checked primary sources plus explicit research queues and evidence limits |

## Evidence policy

The project labels checked primary evidence as `[RESEARCHED]`, calculations as `[DERIVED]`, practical but non-universal guidance as `[DESIGN HEURISTIC]`, and project choices as `[PROPOSAL]`. Unchecked claims remain `[ASSUMPTION]`. Source results and design inferences are separate fields in [`research/bibliography.yaml`](research/bibliography.yaml).

## Scope and limitations

- The simulator is deliberately transparent and small. It models expected combat pacing, not animation frames, navigation, player psychology, networking, or engine physics.
- Atlas values are seeds for exploration, not balanced production content.
- External assets are indexed by link and license metadata; assets are not redistributed here.
- Research entries should be checked against their primary source before being used for a high-stakes production decision.

## License

MIT is suggested and included because it is simple and permissive for tools, schemas, and example code. Third-party papers, trademarks, linked assets, and engine documentation retain their own licenses and are not covered by this repository's MIT license. See [`LICENSE`](LICENSE) and [`THIRD_PARTY_NOTICE.md`](THIRD_PARTY_NOTICE.md).

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md). New atlas entries should identify their gameplay purpose, tuning knobs, counterplay, accessibility risks, and evidence provenance.

## Roadmap

The current release establishes the v1 laboratory. Next work adds richer combat traces and player policies, expands to 100–150 skill variants/30–50 monsters/50+ boss patterns, and validates engine adapters plus full genre-specific vertical slices. See [`docs/roadmap.md`](docs/roadmap.md) and [`CHANGELOG.md`](CHANGELOG.md).

The Unity asset ecosystem expansion is documented in [`research/UNITY_ASSET_ECOSYSTEM_REPORT.md`](research/UNITY_ASSET_ECOSYSTEM_REPORT.md), with normalized source records in [`atlas/unity-asset-sources.yaml`](atlas/unity-asset-sources.yaml) and a current public-repository snapshot in [`research/unity-open-repositories.yaml`](research/unity-open-repositories.yaml).

The original conversation requirements and the gaps closed in this release are summarized in [`docs/design-history.md`](docs/design-history.md).
