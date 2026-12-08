"""Export a generated BLEND as a raw diagnostic GLB, not production geometry."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from human3d.blender_export import export_glb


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
    print(json.dumps(export_glb(human, args.output)))


if __name__ == "__main__":
    main()
