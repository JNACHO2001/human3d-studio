"""Experimental Blender GLB export; never silently bake away shape keys."""
from pathlib import Path
from .glb import inspect_glb


def export_glb(human, path):
    import bpy
    path = Path(path).resolve()
    if path.suffix.lower() != ".glb" or path.exists():
        raise ValueError("Expected a new .glb path")
    # MPFB helper-mask modifiers cannot simply be applied with shape keys.
    # Export is explicitly a raw topology diagnostic until a shared vertex
    # remapping for the visible surface and all morphs is implemented.
    keys = human.data.shape_keys
    expected = len(keys.key_blocks) - 1 if keys else 0
    if expected <= 0:
        raise RuntimeError("Expected editable shape keys")
    selected = list(bpy.context.selected_objects)
    active = bpy.context.view_layer.objects.active
    try:
        bpy.ops.object.select_all(action="DESELECT")
        human.select_set(True)
        bpy.context.view_layer.objects.active = human
        path.parent.mkdir(parents=True, exist_ok=True)
        result = bpy.ops.export_scene.gltf(filepath=str(path), export_format="GLB",
                                           use_selection=True, export_apply=False,
                                           export_morph=True)
        if "FINISHED" not in result:
            raise RuntimeError("GLB export failed")
        report = inspect_glb(path)
        if len(report["meshes"]) != 1 or report["meshes"][0]["morph_count"] != expected:
            raise RuntimeError("Morph count changed during export")
        report["raw_helper_geometry_possible"] = True
        return report
    finally:
        bpy.ops.object.select_all(action="DESELECT")
        for obj in selected:
            obj.select_set(True)
        bpy.context.view_layer.objects.active = active
