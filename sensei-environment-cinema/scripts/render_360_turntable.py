"""
render_360_turntable.py — Renders Gate 2 approval previews:
1. 4-angle 360-degree overview of the complete film set.
2. Character & Indian Ghost turnaround renders in set lighting.
Run inside Blender before animating any scene.
"""
import math
import os
import bpy
from mathutils import Vector


def setup_preview_camera(name="Gate2_PreviewCam"):
    if name in bpy.data.objects:
        cam_obj = bpy.data.objects[name]
    else:
        cam_data = bpy.data.cameras.new(name)
        cam_obj = bpy.data.objects.new(name, cam_data)
        bpy.context.scene.collection.objects.link(cam_obj)
    cam_obj.data.lens = 35.0
    bpy.context.scene.camera = cam_obj
    return cam_obj


def look_at(obj, target_pt):
    direction = Vector(target_pt) - obj.location
    rot_quat = direction.to_track_quat("-Z", "Y")
    obj.rotation_euler = rot_quat.to_euler()


def render_360_set(output_dir="//renders/gate2_set_360", center=(0, 0, 1.5), radius=8.0, height=3.2):
    os.makedirs(bpy.path.abspath(output_dir), exist_ok=True)
    cam = setup_preview_camera()
    scene = bpy.context.scene
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 100
    scene.render.pixel_aspect_x = 1.0
    scene.render.pixel_aspect_y = 1.0
    scene.render.image_settings.file_format = "PNG"

    angles_deg = [0, 90, 180, 270]
    for deg in angles_deg:
        rad = math.radians(deg)
        cam.location = (
            center[0] + radius * math.cos(rad),
            center[1] + radius * math.sin(rad),
            height,
        )
        look_at(cam, center)
        scene.render.filepath = os.path.join(bpy.path.abspath(output_dir), f"set_360_{deg:03d}.png")
        bpy.ops.render.render(write_still=True)
    print(f"[GATE2] Rendered 360 set views to {output_dir}")


if __name__ == "__main__":
    render_360_set()
