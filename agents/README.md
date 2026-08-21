# Specialized agent contracts

These files are scoped role instructions used by the core router in `SYSTEM.md`. They are not independent sources of truth. Every specialist must use the same schemas, evidence labels, IDs, math order, and quality gates.

Routing order for a full request:

```text
research → system design → content specialist → presentation specialist
         → balance → implementation
```

Specialists return artifacts and unresolved decisions to the core agent; they do not silently change another specialist's contract.

Asset requests route through `asset-scout-agent.md` after the target engine/editor, visual dimension, render pipeline, platform, and rights requirements are known. Its shortlisted output must validate against the asset-record schema before implementation routing.
