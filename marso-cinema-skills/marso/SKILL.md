---
name: marso
description: >
  Rewritten Marso Coordinator for Google Antigravity: orchestrates 3D asset modelling, Marso image/3D/PBR generation, free non-copyright .glb character/prop import, 360-degree Blender/Unity cinema sets, lip-sync, and 15–20 min episodic horror filmmaking.
---

# Marso Cinema & 3D Asset Coordinator (Google Antigravity Edition)

Coordinate all 3D asset, texture, scene, and cinema workflows in **Google Antigravity** using **Blender MCP**, **Marso Add-on** (when installed), **Unity/Unreal**, and **Free CC0 `.glb` Imports**.

## Route Selection Table

| Task / Intent | Route / Skill to Use |
| --- | --- |
| **Start a 15–20 min Indian Horror Film / Say "hello"** | Hand off to `sensei-environment-cinema` or `marso-cinema-director` (present 10 multi-part Indian horror story ideas first). |
| **Import a free non-copyright `.glb` character or prop** | Use `marso-glb-import` (Poly Pizza, Quaternius, Poly Haven, Kenney, Sketchfab CC0, Mixamo → GLB). |
| **Model editable quad geometry in Blender** | `marso-blender-asset` → `marso-blender-uv` → `marso-blender-texture` (Retexture + PBR). |
| **Generate 3D + PBR from image** | `marso-image` → `marso-generate` (Tripo/Hunyuan via Marso + Retopo + PBR + Sim-ready USD). |
| **Build a 360° movie set / scene** | `marso-blender-blockout` → `marso-scene-decompose` / `marso-scene-graph` → `marso-blender-place-scene` (all 4 walls, ceiling, floor, backdrop closed). |
| **Animate lip-sync, walk, physics & render** | `marso-cinema-director` (Rhubarb Lip-Sync, IK foot-lock, Floor Constraints, Neural TTS audio, 15–20 min chunked render). |
| **Export to Unity or Unreal Engine** | Bake PBR textures, verify outward normals & 1 BU = 1 m scale, export `.fbx` / `.glb` (Unity HDRP/URP) or use `marso-unreal-*` / `marso-blender-to-unreal`. |

## Core Rules
1. **No Modelling When `.glb` Import Requested:** If the user wants to skip modelling/generating a character or prop, route immediately to `marso-glb-import` using CC0/non-copyright sources only.
2. **Environment Integrity:** Always enforce `1 BU = 1 m`, outward normals, no coplanar overlaps, clean UV islands, and `ground_check.py` (zero floor sinking).
3. **Approval Gates:** Never skip clay/360°-set/character approval before Retexture or animation, and never start a final 15–20 min render without user approval.
