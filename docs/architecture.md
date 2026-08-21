# Architecture

RPG System Architect keeps authored definitions, runtime state, authoritative combat, AI, presentation, and analytics separate.

```text
Content definitions (schemas + atlas)
             ↓
Import / validation / version migration
             ↓
CombatCore ──────────────→ CombatEventBus ─────────────→ Telemetry
  ├─ AttributeSystem             │
  ├─ DamageResolver              ├→ AI observers
  ├─ EffectSystem                └→ Presentation routers
  ├─ AbilitySystem                      ├─ AnimationBridge
  ├─ TargetingSystem                    ├─ VFXRouter
  └─ ResourceSystem                     ├─ SFXRouter
                                        ├─ CameraFeedback
AI                                      └─ CombatUI
  ├─ Perception
  ├─ Decision
  ├─ Navigation
  ├─ EncounterDirector
  └─ BossStateMachine
```

## Ownership

| Layer | Owns | Must not own |
|---|---|---|
| Definition | stable IDs, base values, tags, references | per-instance cooldown/HP |
| Runtime | current resources, cooldowns, effects, phase | source-of-truth asset edits |
| Combat core | validation, hit/effect resolution, authoritative events | particles, audio playback |
| AI | selection policy and intent | cosmetic success/failure |
| Presentation | readable feedback and quality variants | authoritative damage/state |
| Analytics | immutable events and experiment metadata | live gameplay decisions unless explicitly designed |

## Event model

Canonical starter events:

```text
AbilityStarted
AbilityCommitted
ProjectileSpawned
HitConfirmed
DamageApplied
CriticalHit
StatusApplied
StatusRemoved
EntityKilled
PhaseChanged
BossMechanicStarted
BossMechanicResolved
LootDropped
LevelUp
```

Each event needs an ID, simulation/game time, source, optional target, content-definition version, semantic tags, and a payload contract. Cosmetic consumers may miss or downgrade an event without changing gameplay truth.

## Versioning

- Definitions use semantic versions.
- Breaking field or meaning changes require migrations.
- Saved games record stable IDs plus the minimum state required to reconstruct runtime objects.
- Simulation reports record model version, content version, seed, and run count.
- Engine adapters transform validated canonical data; they do not fork balance data silently.

## Engine adapters

- Unreal: Data Assets/Tables, Attribute Sets, Gameplay Abilities/Effects/Tags/Tasks/Cues.
- Unity: ScriptableObject definitions, runtime components/services, typed events, pooled presentation.
- Godot: Resources for definitions, Nodes for behavior, Signals for events.
- Web/custom: generated JSON/TypeScript types, deterministic core modules, pooled effects.
