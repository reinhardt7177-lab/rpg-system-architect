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
| asset-record | source, Unity compatibility, rights, provenance, quality tests, approval |

Schema validity establishes structure, not balance, reference existence, or gameplay fairness. Cross-file ID resolution and semantic audits are roadmap items.

For asset records, schema validity also does not establish copyright ownership or legal permission. Only a verified source and project-owner approval may move a record to `project_approved`.
