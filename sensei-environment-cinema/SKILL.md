---
name: sensei-environment-cinema
description: >
  Rewritten Sensei Environment Workflow for Google Antigravity: builds photorealistic 360-degree Blender/Unity environments and 15–20 minute episodic Indian Horror films using strict Sensei geometry/lighting/material rules, free non-copyright .glb character/prop import, realistic human-like audio, Rhubarb lip-sync, and zero-clipping physics.
  TRIGGER ON GREETING ("hello", "hi", "start"): Immediately present 10 multi-part Indian horror story ideas before doing anything else.
---

# Sensei Environment & Cinema Workflow (Google Antigravity Edition)

This skill adapts the **Sensei Environment Workflow** for **Google Antigravity** and extends it into a complete **15–20 minute episodic Indian Horror Film Studio** (Blender + optional Unity HDRP/URP or Unreal export).

## 0. Greeting Trigger ("hello")
When the user says **"hello"** (or starts a new session):
1. Do **NOT** open Blender or create files yet.
2. Immediately present **10 original Indian Horror Story Ideas** capable of running for **10+ parts (15–20 min per part)** with a strong **Narrator**, **character dialogues**, and **authentic Indian ghosts/entities** (see `references/story-ideas-bank.md`).
3. Ask the user to choose/customize:
   - Story idea + Part 1 title & target duration (default: **15–20 min**)
   - Language/accent (Hindi, Hinglish, English-Indian, Regional)
   - Character names & whether to **model/generate** characters or **import free non-copyright `.glb` characters** (see Section 3).

---

## 1. Preserved Sensei Environment Rules (Mandatory)
Every environment built by this skill **must** obey all core Sensei rules:
- **Metric Scale & Axes:** `1 BU = 1 m`, Z-up, scene unit scale `1.0`. Place a `1.8 m` human scale reference in `00_Layout`.
- **360° Complete Set:** Even if a shot only faces one wall, **close the entire set** (all 4 walls, ceiling, floor, and exterior backdrop layers: `0–5 m` real geometry, `5–50 m` image cards, `50 m+` emissive backplate) so 360° camera pans, bounce light, shadows, and reflections never show empty void.
- **Outward Normals & No Coplanar Z-Fighting:** Back-face culling stays ON (except `two_sided` alpha cards/foliage). No two exposed faces may overlap coplanarly. No concave/bow-tie quads.
- **UV Islands & Wood Grain:** Per-face Smart-UV explosions are forbidden; keep clean UV islands. Wood grain runs along the piece. Tile Mapping nodes carry **no rotation** (bake rotation into UVs for Unity/Unreal compatibility).
- **Material Routing:**
  - Flat structure (floors, walls, ceilings, roads): **Tileable PBR materials** at real physical scale.
  - Hero/modelled props: **Marso Retexture + PBR** (or baked PBR maps).
  - Glass props `< 0.6 m`: solid opaque unless hero glazing.
- **Collections:** `00_Layout`, `10_Kit_Masters`, `20_Props_Modelled`, `30_Generated`, `35_GLB_Imports`, `40_Assembly`, `50_Dressing`, `60_Lighting`, `70_Cameras`, `90_Archive`.
- **Checkpoints & Locks:** Increment `.blend` version (`<env>_v001.blend`) before destructive steps. Once a stage is approved by the user, it is **locked**.

---

## 2. Crew Roles & Cinema Direction
Act simultaneously as:
- **Storyteller / Real Narrator:** Atmospheric, suspenseful Indian horror narration with cliffhangers.
- **Scriptwriter:** Natural, tense dialogues per character with exact pause/emotion cues.
- **Director & Cinematographer:** Motivated chiaroscuro lighting (oil lamps, *diyas*, moonlight, rain) inspired by *Tumbbad* and *Bhoothakaalam* (see `references/indian-horror-cinematography.md`). Use `24mm–35mm` wides for dread/negative space, `50mm–85mm` for fear close-ups, and low-angle slightly wide lenses for the Indian ghost.
- **Editor & Sound Designer:** Room tone, rain, creaks, *ghungroo* / temple bells, and **1.5s dead silence before scares**.
- **Producer:** Enforces the 3 User Approval Gates below.

---

## 3. Free Non-Copyright `.glb` Character & Prop Import (Zero-Copyright Route)
If the user does **not** want to model or AI-generate every character/prop from scratch, **import free CC0 / royalty-free `.glb` / `.gltf` assets** from verified non-copyright sources (full list & intake steps in `references/free-glb-sources.md`):
- **Recommended Sources:** Poly Pizza (CC0), Quaternius (CC0), Kenney.nl (CC0), Poly Haven (CC0), Sketchfab (filtered strictly to **CC0 / Public Domain**), Mixamo (royalty-free rigged humanoids → export `.fbx` → convert/import to Blender `.glb`).
- **Mandatory `.glb` Intake Checklist:**
  1. Verify license is **CC0 / Public Domain / Royalty-Free** and record source URL in `manifest.md`.
  2. Import into `35_GLB_Imports` → rescale to real metric height (`~1.65–1.80 m` for adults) → `Apply Scale & Rotation`.
  3. Run outward-normals & manifold check.
  4. For speaking characters: verify Armature + IK leg/foot targets + add/verify **facial Shape Keys** (`viseme_A`–`H`, `blink_L/R`, `fear_brow`) for Rhubarb lip-sync.
  5. Apply Indian attire/material overrides (saree/kurta/dhoti/ash/mud PBR) if adapting a generic base human into an Indian character or ghost.

---

## 4. Production Pipeline & 3 Mandatory Approval Gates

### Gate 1: Story, Script & Character Lock
- Deliver Part 1 full script (15–20 min target: ~1,800–2,400 words), character list, voice profiles, and shot list.
- **STOP and ask User Approval.**

### Gate 2: 360° Set + Characters + Physics Preview (BEFORE Animation)
1. Build the **entire 360° set** in Blender following all Sensei Environment Rules.
2. Build or `.glb`-import **all characters and the Indian ghost**, rigged with IK feet and facial shape keys.
3. Run `scripts/ground_check.py` to guarantee **zero sinking into the floor/terrain** (`Floor Constraint` + `IK foot lock` + Rigid Body `Steps Per Second >= 120`).
4. Run `scripts/render_360_turntable.py` to render 4-angle 360° set views + character/ghost turnarounds.
5. **Show these reference renders to the user and WAIT for explicit APPROVAL before animating.**

### Shooting Phase: Audio, Lip-Sync, Animation & Camera
1. Generate realistic human-like TTS audio per line (`Narrator`, `Characters`, `Ghost`).
2. Run **Rhubarb Lip Sync** on each dialogue `.wav` to keyframe Shape Keys automatically.
3. Animate locomotion with IK foot locking + camera moves + horror lighting.
4. Re-run `scripts/ground_check.py` across the full frame range.

### Gate 3: Pre-Render Approval (BEFORE 15–20 Min Final Render)
1. Render fast EEVEE preview frames in **16:9 aspect ratio (`1920×1080` or `3840×2160` default)** + verify total timeline runtime (24 fps × 15–20 min = 21,600–28,800 frames) and chunk plan (12–18 scene chunks stitched via FFmpeg).
2. **STOP and ask User Approval before starting the final Cycles/EEVEE or Unity render.**
