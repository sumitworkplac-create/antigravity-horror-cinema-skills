# Free Non-Copyright `.glb` / CC0 3D Character & Prop Sources

If you do not want to model or AI-generate a character, ghost base, or prop from scratch, import **free, non-copyright (CC0 / Public Domain / Royalty-Free)** `.glb` / `.gltf` assets from these verified sources:

## 1. Curated Free Non-Copyright `.glb` Websites

| Website | URL | License | Best For |
| --- | --- | --- | --- |
| **Poly Pizza** | https://poly.pizza/ | CC0 / CC-BY (filter CC0) | Free `.glb` props, furniture, trees, stylized/realistic environment objects |
| **Quaternius** | https://quaternius.com/ | **CC0 (Public Domain)** | Free rigged characters, horror/village/medieval packs, trees, props in `.glb` & `.fbx` |
| **Poly Haven** | https://polyhaven.com/models | **CC0 (Public Domain)** | Photoreal 3D props, furniture, rocks, nature, and 4K/8K PBR textures & HDRIs |
| **Kenney.nl** | https://kenney.nl/assets | **CC0 (Public Domain)** | Clean modular props, graveyard/building kits in `.glb` |
| **Sketchfab (CC0 Filter)** | https://sketchfab.com/features/free-3d-models | Filter strictly **CC0** | Realistic characters, statues, Indian antiques, doors, lamps in `.glb` |
| **Mixamo (Adobe)** | https://www.mixamo.com/ | Royalty-Free (free Adobe account) | Pre-rigged humanoid characters + 2,000+ walk/run/scared/crawl animations (export `.fbx` → Blender → `.glb`) |
| **AmbientCG** | https://ambientcg.com/ | **CC0 (Public Domain)** | Tileable PBR materials (wet stone, plaster, mud, wood, rust) for 360° sets |

> **Copyright Rule:** Always verify the asset card says **CC0 (Public Domain)** or **Royalty-Free Commercial OK** before importing. Never import copyrighted or `CC-BY-NC` assets if the film will be monetized/published. Record the asset URL and license in `manifest.md`.

---

## 2. Mandatory Blender `.glb` Intake & Auto-Fix Pipeline

Whenever a `.glb` character or prop is imported into Blender (`bpy.ops.import_scene.gltf(filepath=...)`):

1. **Collection & Naming:** Move imported objects into `35_GLB_Imports` and rename cleanly (`<env>_glb_<name>_v01`).
2. **Real Metric Scale:** Rescale to real-world meters (`1 BU = 1 m`; adult human = `1.65–1.80 m`), then run `bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)`.
3. **Normals & Back-Face Culling:** Verify all normals face outward (`mesh.calc_normals()` / `normals_make_consistent(inside=False)`), and keep back-face culling ON (important for Unity/Unreal).
4. **Character Rig & Lip-Sync Prep:**
   - If the `.glb` already has an Armature: add **IK targets** to feet and a **Floor Constraint** (`Z >= floor_height`) so feet never sink into the ground.
   - If the `.glb` lacks facial Shape Keys: add `viseme_A`, `viseme_B`, `viseme_C`, `viseme_D`, `viseme_E`, `viseme_F`, `viseme_G`, `viseme_H`, `blink_L`, `blink_R`, `fear_brow` so **Rhubarb Lip Sync** can animate the mouth automatically.
5. **Indian Horror Adaptation (Optional):**
   - Swap or layer Indian attire (saree, dhoti, kurta, dupatta with Cloth physics) and weathered PBR shaders (wet mud, ash, sindoor/haldi, dark chiaroscuro skin/fabric roughness) so even a generic CC0 base human looks authentically Indian.
6. **Ground Check:** Run `scripts/ground_check.py` to confirm zero floor sinking.
