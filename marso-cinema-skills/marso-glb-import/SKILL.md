---
name: marso-glb-import
description: >
  Import free, non-copyright (CC0 / Public Domain / Royalty-Free) .glb/.gltf 3D characters, Indian-adaptable humanoids, and props into Blender without modelling from scratch. Includes license verification, metric scaling, outward normals, rig/lip-sync shape-key prep, and floor-collision grounding.
---

# Marso Free Non-Copyright `.glb` Import

Use this skill whenever the user says **not to model/generate** a character or prop from scratch and instead wants to **import a free, non-copyright `.glb` model**.

## 1. Approved Free Non-Copyright Sources
Only source models from **CC0 / Public Domain / Royalty-Free** libraries:
- **Poly Pizza** (`https://poly.pizza/` — filter CC0)
- **Quaternius** (`https://quaternius.com/` — 100% CC0 rigged characters & props)
- **Poly Haven** (`https://polyhaven.com/models` — 100% CC0 photoreal props & textures)
- **Kenney.nl** (`https://kenney.nl/assets` — 100% CC0 modular assets)
- **Sketchfab** (`https://sketchfab.com/features/free-3d-models` — filter strictly **CC0**)
- **Mixamo** (`https://www.mixamo.com/` — royalty-free rigged humanoids + walk/scared animations, exported as `.fbx` and converted to `.glb`/Blender)

## 2. Blender Import & Repair Steps
1. Import via `bpy.ops.import_scene.gltf(filepath="<path>.glb")` into collection `35_GLB_Imports`.
2. **Scale & Transforms:** Measure bounding-box height. Scale adult humans to `1.65–1.80 m` (`1 BU = 1 m`), then apply Rotation & Scale (`Ctrl+A`).
3. **Normals & Materials:** Recalculate normals outside (`inside=False`), enable back-face culling, and verify PBR Principled BSDF connections (or run Marso Retexture/PBR if surface needs Indian horror realism).
4. **Lip-Sync & Grounding (For Characters):**
   - Add IK foot targets + **Floor Constraint** (`Z >= floor_height`) so characters never sink into the floor.
   - Add/verify facial Shape Keys (`viseme_A`–`H`, `blink_L/R`, `fear_brow`) for Rhubarb lip-sync.
5. **Log License:** Record source website, asset name, and CC0/Royalty-Free license in `manifest.md`.
