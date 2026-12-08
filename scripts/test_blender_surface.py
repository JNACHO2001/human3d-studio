"""Synthetic Blender integration test; no external human assets required."""
import sys
from pathlib import Path
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import bpy
from human3d.blender_surface import copy_body_surface
from human3d.blender_export import export_glb


def main():
    mesh = bpy.data.meshes.new("Fixture")
    mesh.from_pydata([(0,0,0),(1,0,0),(0,1,0),(0,0,1)], [], [(0,1,2),(0,1,3)])
    mesh.update()
    obj = bpy.data.objects.new("Fixture", mesh)
    bpy.context.collection.objects.link(obj)
    group = obj.vertex_groups.new(name="body")
    group.add([0,1,2], 1.0, "REPLACE")
    mask = obj.modifiers.new("Hide helpers", "MASK")
    mask.vertex_group = "body"
    obj.shape_key_add(name="Basis")
    key = obj.shape_key_add(name="TestMorph")
    key.data[2].co.z = 0.25
    key.value = 0.4
    surface = copy_body_surface(obj)
    assert len(surface.data.vertices) == 3
    assert len(surface.data.polygons) == 1
    assert len(obj.data.vertices) == 4
    copied = surface.data.shape_keys.key_blocks["TestMorph"]
    assert abs(copied.data[2].co.z - 0.25) < 1e-6
    assert abs(copied.value - 0.4) < 1e-6
    with tempfile.TemporaryDirectory() as tmp:
        report = export_glb(surface, Path(tmp) / "fixture.glb")
        assert report["meshes"][0]["morph_count"] == 1
        assert report["meshes"][0]["morph_names"] == ["TestMorph"]
    print("Synthetic Blender surface/export test passed")


if __name__ == "__main__":
    main()
