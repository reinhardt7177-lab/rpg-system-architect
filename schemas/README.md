# Data contracts

All schemas use JSON Schema draft 2020-12 and are intentionally engine-neutral.

| Schema | Responsibility |
|---|---|
| character | individual identity, stats, resources, learned skills |
| class | role, growth, resources, unlock schedule, equipment access |
| skill | activation, targeting, timing, cost, effects, presentation |
| status | stacking, duration, modifiers, periodic effects, cleanse |
| monster | enemy stats, behavior loop, skills, rewards |
| boss | phases, patterns, timing/counterplay, rewards |
| encounter | executable starter-simulator scenario |
| item | equipment/consumable/material definition and economy fields |
| loot-table | weighted item entries and roll contract |

Schema validity establishes structure, not balance, reference existence, or gameplay fairness. Cross-file ID resolution and semantic audits are roadmap items.
