# Boss generation prompt

```text
/boss

Create a level-30 fire golem boss for a solo real-time action RPG.

Constraints:
- target fight length: 4 minutes
- difficulty: hard but readable
- phases: 3
- player: melee-focused target build at intended gear
- arena: circular, 26 m diameter
- content budget: 8 patterns, at most 3 add archetypes

Return:
1. constraints, assumptions, and reference player profile;
2. schema-valid boss and skill YAML;
3. target TTK and damage-budget derivation;
4. pattern timeline with telegraph, active, and recovery windows;
5. gameplay-event to VFX/SFX/UI routing;
6. 10,000-run simulation plan for novice, target, and expert policies;
7. quality audit and engine-neutral implementation acceptance tests.
```
