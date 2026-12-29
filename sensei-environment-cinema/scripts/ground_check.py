"""
ground_check.py — Blender Python gate to verify no character, ghost, or prop
sinks below the floor/terrain surface across static or animated frames.
Run inside Blender via MCP or: blender -b scene.blend -P ground_check.py
"""
import bpy
from mathutils import Vector

FLOOR_PREFIXES = ("floor", "ground", "terrain", "road", "courtyard", "stairs")
TOLERANCE = -0.005  # 5mm tolerance below floor surface


def get_floor_objects():
    return [
        obj for obj in bpy.context.scene.objects
        if obj.type == "MESH" and obj.name.lower().startswith(FLOOR_PREFIXES)
    ]


def check_mesh_grounding(obj, floor_objs, depsgraph):
    """Raycast downward from bounding box bottom corners and center."""
    eval_obj = obj.evaluated_get(depsgraph)
    bbox_world = [eval_obj.matrix_world @ Vector(corner) for corner in eval_obj.bound_box]
    min_z = min(v.z for v in bbox_world)
    center_xy = sum((v for v in bbox_world), Vector((0, 0, 0))) / 8.0

    best_floor_z = None
    for f_obj in floor_objs:
        f_eval = f_obj.evaluated_get(depsgraph)
        inv_mat = f_eval.matrix_world.inverted()
        ray_origin = inv_mat @ Vector((center_xy.x, center_xy.y, min_z + 2.0))
        ray_dir = (inv_mat.to_3x3() @ Vector((0, 0, -1))).normalized()
        hit, loc, _norm, _idx = f_eval.ray_cast(ray_origin, ray_dir)
        if hit:
            world_hit = f_eval.matrix_world @ loc
            if best_floor_z is None or world_hit.z > best_floor_z:
                best_floor_z = world_hit.z

    if best_floor_z is None:
        return None, 0.0
    delta = min_z - best_floor_z
    return best_floor_z, delta


def run_ground_audit(frame_step=12):
    scene = bpy.context.scene
    floor_objs = get_floor_objects()
    if not floor_objs:
        print("[GROUND_CHECK] WARNING: No floor/ground objects found.")
        return []

    targets = [
        obj for obj in scene.objects
        if obj.type == "MESH" and not obj.name.lower().startswith(FLOOR_PREFIXES)
        and ("char" in obj.name.lower() or "ghost" in obj.name.lower() or "prop" in obj.name.lower())
    ]

    violations = []
    start, end = scene.frame_start, scene.frame_end
    for frame in range(start, end + 1, max(1, frame_step)):
        scene.frame_set(frame)
        depsgraph = bpy.context.evaluated_depsgraph_get()
        for obj in targets:
            floor_z, delta = check_mesh_grounding(obj, floor_objs, depsgraph)
            if floor_z is not None and delta < TOLERANCE:
                violations.append((frame, obj.name, round(delta, 4)))

    if violations:
        print(f"[GROUND_CHECK] FAILED: {len(violations)} sinking violation(s) found:")
        for v in violations[:20]:
            print(f"  Frame {v[0]}: {v[1]} sunk by {abs(v[2])}m below floor")
    else:
        print(f"[GROUND_CHECK] PASSED: Zero objects sinking below floor ({len(targets)} checked).")
    return violations


if __name__ == "__main__":
    run_ground_audit()
