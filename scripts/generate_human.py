"""Blender headless proof of concept; writes a new BLEND in a disposable scene."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from human3d.parameters import BodyParameters
from human3d.mpfb_adapter import create_human


def main():
    import bpy
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--volume", type=float, default=0.5)
    parser.add_argument("--muscle", type=float, default=0.5)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    output = args.output.resolve()
    if output.suffix.lower() != ".blend" or output.exists():
        raise ValueError("Output must be a new .blend path")
    if not bpy.app.background:
        raise RuntimeError("Run this script in a disposable background session")
    params = BodyParameters(body_volume=args.volume, muscularity=args.muscle)
    human = create_human(params)
    output.parent.mkdir(parents=True, exist_ok=True)
    result = bpy.ops.wm.save_as_mainfile(filepath=str(output))
    if "FINISHED" not in result or not output.is_file():
        raise RuntimeError("BLEND save failed")
    print(json.dumps({"mesh": human.name, "vertices": len(human.data.vertices),
                      "shape_keys": len(human.data.shape_keys.key_blocks) if human.data.shape_keys else 0,
                      "height_calibrated": False, "output": str(output)}))


if __name__ == "__main__":
    main()
