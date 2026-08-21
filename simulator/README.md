# Simulators

| Module | Purpose | Main limitation |
|---|---|---|
| combat_simulator | seeded event combat and phase exposure | hit chance compresses many action-game behaviors |
| boss_simulator | phase-required boss wrapper | does not model individual pattern timelines yet |
| progression_simulator | XP, encounters, and time curve | one expected encounter profile |
| economy_simulator | source/sink and afford time | expected flow, not cohort distributions |
| monte_carlo | repeat combat across seeds | cannot expose missing mechanics by itself |
| balance_report | bounded direction-setting suggestions | heuristic, not an optimizer |
| validate | YAML/JSON Schema validation | structural validity only |

Every report records a model version, input scenario, assumptions, and limitations. Starter models are deliberately readable so designers can challenge the equations and extend the missing mechanics.
