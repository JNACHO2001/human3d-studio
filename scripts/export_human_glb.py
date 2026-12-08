"""Export a body-only diagnostic GLB with preserved shape keys."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from human3d.blender_export import export_glb
from human3d.blender_surface import copy_body_surface


def main():
    import bpy
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if not bpy.app.background:
        raise RuntimeError("Use a background Blender session")
    human = bpy.data.objects.get("Human3D")
    if human is None or human.type != "MESH":
        raise RuntimeError("Human3D mesh not found")
    surface = copy_body_surface(human)
    try:
        report = export_glb(surface, args.output)
        report.pop('raw_helper_geometry_possible', None)
        report['surface_extracted'] = True
        print(json.dumps(report))
    finally:
        mesh = surface.data
        bpy.data.objects.remove(surface, do_unlink=True)
        bpy.data.meshes.remove(mesh)


if __name__ == "__main__":
    main()
