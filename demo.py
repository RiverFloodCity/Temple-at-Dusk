"""Build the temple's outer shell and play the actual C01 camera in a new scene."""
import json
import sys
from pathlib import Path

import bpy
from mathutils import Vector

root = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(root / "studio"))
from lib.craft import cam, key, linear_keys
from sets import temple


def build():
    scene = bpy.data.scenes.new("Temple at Dusk · C01")
    bpy.context.window.scene = scene
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 16
    scene.render.resolution_x = 960
    scene.render.resolution_y = 540
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.world = bpy.data.worlds.new("Dusk")
    scene.world.color = (0.29, 0.34, 0.45)
    sun = bpy.data.lights.new("West", 'SUN')
    sun.energy = 4.2
    sun.color = (1.0, 0.68, 0.42)
    light = bpy.data.objects.new(sun.name, sun)
    scene.collection.objects.link(light)
    light.rotation_euler = Vector((1.0, 0.4, -0.42)).to_track_quat('-Z', 'Y').to_euler()

    # Choose the original shader's noise branch in place of external image maps.
    surface = temple.surface
    def stone(name, col, rough=.4, metal=0, tex=None, *args, **kw):
        return surface(name, col, rough, metal, None, *args, **kw)

    temple.surface = stone
    try:
        model = temple.Temple(temple.Air())
        model.integrated = model.watch = model.vents = False
        model.foundation()
        model.mass()
        model.gate()
        model.spires()
        model.roof()
    finally:
        temple.surface = surface

    track = json.loads((root / "Conform/cut/S01.json").read_text(encoding="utf-8"))
    scene.frame_start, scene.frame_end = track["interval"]
    lens = cam("C01", (0, -5000, 450), (0, 0, 450), 67, clip=(3, 60000))
    lens.rotation_mode = 'QUATERNION'
    for f, row in enumerate(track["keys"], track["first"]):
        key(lens, "location", f, row[:3])
        key(lens, "rotation_quaternion", f, row[3:7])
        key(lens.data, "lens", f, row[7])
        key(lens.data, "shift_x", f, row[9])
        key(lens.data, "shift_y", f, row[10])
    linear_keys(lens)
    linear_keys(lens.data)
    scene.frame_set(96)
    for area in bpy.context.screen.areas:
        if area.type == 'VIEW_3D':
            view = area.spaces.active
            view.camera = lens
            view.clip_end = 60000
            view.clip_start = 1
            view.region_3d.view_perspective = 'CAMERA'
            view.overlay.show_overlays = False
    print("C01 ready,", len(scene.objects), "objects", flush=True)


if __name__ == "__main__":
    build()
