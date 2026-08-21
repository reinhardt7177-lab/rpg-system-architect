# Design history and requirement trace

RPG System Architect grew from a design conversation about whether RPG progression, combat, skills, monsters, bosses, and game feel could be reconstructed as one reusable system rather than a collection of unrelated formulas.

The public conversation snapshot is available at [RPG 로직 논문 분석](https://chatgpt.com/share/6a879fca-8894-83e8-9572-c4a13be33581). It is project context, not an academic or technical source. Claims originating there are independently verified in `research/bibliography.yaml` or labeled as proposals/assumptions.

## Decisions carried into the repository

- Build a package, not one prompt: core instruction, evidence library, math, atlases, schemas, simulators, specialist contracts, examples, and implementation docs.
- Treat RPG rules as generators that define a possibility space and require evaluation of outputs and failure modes.
- Represent skills through trigger, delivery, target, shape, effect, element, timing, cost, modifier, and feedback axes.
- Represent VFX through anticipation, origin, motion, impact, persistence, and dissipation.
- Keep gameplay authority separate from animation/VFX/SFX/camera/UI routing.
- Model bosses as phase/pattern/mechanic timelines with telegraph, reaction, recovery, and reward—not large HP pools.
- Use Monte Carlo simulation and play traces to prioritize tuning, while preserving human readability/fairness playtests.
- Support Unity, Unreal, Godot, and web/mobile through canonical engine-neutral data plus adapters.
- Track asset provenance and leave uncertain license claims unverified.

## v1 gaps identified and closed

- Atlas coverage expanded to 40 skill, 20 monster, and 30 boss-pattern archetypes.
- The fire-golem example now contains eight authored boss patterns and a reproducible four-minute combat baseline.
- Research coverage includes the original RPG-as-PCG paper lead, automated boss/difficulty testbeds, engine documentation, VFX tools, and redundant-cue accessibility guidance.
- Added class, item, and loot-table contracts; targeting, encounter, boss-mechanic, SFX, and animation primitives.
- Added progression/economy calculators, multi-seed Monte Carlo summaries, skill-use/damage/death-share metrics, and explicit unsupported resource metrics.
- Added specialized research, design, content, balance, presentation, asset, and implementation agent contracts.

## v0.3 Unity asset expansion

- Researched first-party Unity documentation, provider license pages, and current public GitHub metadata for 2D, 2.5D, 3D, VFX, animation, UI, and audio production.
- Distinguished public code, open content, free downloads, royalty-free services, Unity Companion License, and Asset Store EULA content.
- Added an asset intake schema that keeps commercial use, attribution, modification, and raw redistribution separate.
- Expanded Asset Scout with render-pipeline, 2D/2.5D/3D import, provenance, performance, accessibility, and project-owner approval gates.
- Added a Unity import-sandbox workflow and preserved external assets as links and records instead of vendored files.

## Deferred to later versions

- 100–150 skill variants, 30–50 monsters, and 50+ boss patterns.
- Runtime resources/statuses/healing/threat/adds/navigation in the combat simulator.
- Telemetry-fitted novice/target/expert policies and trace visualization.
- Engine adapters validated inside real sample projects.
- Project-approved asset licensing and redistribution review.
