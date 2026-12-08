"""Render clay previews of the actual exported GLB, not the source mesh."""
import argparse
import sys
from pathlib import Path
import bpy
from mathutils import Vector


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args(sys.argv[sys.argv.index("--") + 1:])
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    bpy.ops.import_scene.gltf(filepath=str(args.input.resolve()))
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    if not meshes:
        raise RuntimeError("GLB contains no mesh")
    material = bpy.data.materials.new("Clay")
    material.diffuse_color = (0.58, 0.62, 0.67, 1)
    material.use_nodes = True
    material.node_tree.nodes.get("Principled BSDF").inputs["Base Color"].default_value = material.diffuse_color
    for obj in meshes:
        obj.data.materials.clear()
        obj.data.materials.append(material)
    depsgraph = bpy.context.evaluated_depsgraph_get()
    coords = [obj.matrix_world @ Vector(corner) for obj in meshes for corner in obj.evaluated_get(depsgraph).bound_box]
    lo = Vector(tuple(min(v[i] for v in coords) for i in range(3)))
    hi = Vector(tuple(max(v[i] for v in coords) for i in range(3)))
    center = (lo + hi) / 2
    span = max(hi - lo)
    if span <= 0:
        raise RuntimeError("Invalid model bounds")
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.display.shading.light = "STUDIO"
    scene.display.shading.color_type = "MATERIAL"
    scene.display.shading.show_shadows = True
    scene.display.shading.show_cavity = True
    scene.render.resolution_x = 768
    scene.render.resolution_y = 1024
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    camera = bpy.data.objects.new("PreviewCamera", bpy.data.cameras.new("PreviewCamera"))
    scene.collection.objects.link(camera)
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = span * 1.2
    camera.data.clip_end = max(100.0, span * 10)
    scene.camera = camera
    args.output.mkdir(parents=True, exist_ok=True)
    for name, direction in [("front", (0,-1,0)), ("side",(1,0,0)), ("back",(0,1,0))]:
        camera.location = center + Vector(direction) * span * 3
        camera.rotation_euler = (center - camera.location).to_track_quat("-Z","Y").to_euler()
        scene.render.filepath = str((args.output / (args.input.stem + "-" + name + ".png")).resolve())
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()
