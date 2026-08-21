# Unity asset integration workflow

This workflow turns an external asset candidate into a reversible, testable project dependency. It applies to 2D, 2.5D, and 3D RPG production.

## 1. Freeze the content contract

Record before downloading:

- Unity editor and package lock;
- Built-in, URP, HDRP, or custom render pipeline;
- target platforms and minimum device;
- camera projection, gameplay distance, and aspect-ratio range;
- 2D/2.5D/3D role, art direction, palette, pixel/texel density;
- memory, draw-call, skinning, overdraw, particle, and audio budgets;
- commercial, attribution, source-file, and redistribution requirements.

## 2. Create the intake record

Copy `templates/asset-record.yaml` and validate it against `schemas/asset-record.schema.json`. Preserve source archives outside the runtime asset folders. Do not mark `project_approved` until the rights and technical tests pass.

Suggested project layout:

```text
Assets/
  _Project/
    Art/               Project-owned normalized assets
    Data/              ScriptableObjects and manifests
    Prefabs/           Project-owned integration prefabs
    Presentation/      VFX/SFX/UI routing
  ThirdParty/
    Provider/Pack/     Unmodified imported dependency when permitted
```

The integration prefab should depend on third-party content; gameplay data should not depend directly on a vendor-specific prefab or file path.

## 3. Import sandbox

Use a disposable Unity project or isolated branch and capture:

- files added outside the expected folder;
- packages and scoped registries added to `manifest.json`;
- editor scripts, native plugins, network calls, services, and build hooks;
- material/shader changes and render-pipeline dependencies;
- warnings, exceptions, serialization upgrades, and reimport time;
- measured runtime cost on the lowest target device.

## 4. Dimension gates

### 2D

- normalize PPU, pivot, filter, compression, mesh type, and Sprite Atlas grouping;
- test Tilemap seams, Physics2D, Sorting Group, normal/mask maps, and peak overdraw;
- keep gameplay hitboxes independent from sprite trimming and animation frames.

### 2.5D

- label every visual as sprite, tile, mesh, billboard, decal, or world-space VFX;
- lock camera projection and transparency sort strategy;
- test SpriteRenderer/MeshRenderer crossings, stairs, tall props, boss footprints, shadows, and transparent effects;
- normalize palette, contrast, pixel/texel density, and ground contact across dimensions.

### 3D

- normalize scale, pivot, forward axis, rig/avatar, root motion, animation naming, and clip boundaries;
- convert materials explicitly and preserve source texture channels;
- create or validate LODs, colliders, lightmap UVs, bounds, and occlusion behavior;
- profile draw calls, triangles, skinning, texture memory, shader variants, and particles.

## 5. Readability and accessibility scene

The acceptance scene should include:

- player, standard enemy, elite, and largest boss silhouette;
- bright/dark environments and the most cluttered arena;
- simultaneous telegraph, projectile, impact, status loop, loot, and UI feedback;
- color-vision simulation or redundant shape/timing/audio cues;
- lowest and highest graphics tiers;
- representative camera shake, zoom, post-processing, and screen aspect ratios.

An asset can be visually attractive and still fail because it hides a telegraph or becomes unreadable at gameplay scale.

## 6. Approval and maintenance

Approval requires:

1. exact source and creator;
2. captured license and required notices;
3. compatible commercial, attribution, modification, and redistribution terms;
4. successful import and build on the locked Unity version;
5. passed lowest-device budget and combat-readability tests;
6. a fallback or removal plan.

On upgrades, diff the source revision, license, third-party notices, package dependencies, import warnings, and measured budgets. Never update a vendor package blindly in the production branch.
