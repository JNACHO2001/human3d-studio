"""Experimental adapter for MPFB2 v2.0.17; run inside Blender."""
from importlib import import_module
from .parameters import BodyParameters


def macro_parameters(parameters, defaults):
    """Map only verified macro controls; reject unsupported regional edits."""
    unsupported = ("abdomen", "chest", "arms", "legs", "hips")
    if any(getattr(parameters, key) != 0.5 for key in unsupported):
        raise NotImplementedError("Regional targets require a verified target mapping")
    macro = dict(defaults)
    macro["weight"] = parameters.body_volume
    macro["muscle"] = parameters.muscularity
    return macro


def create_human(parameters: BodyParameters):
    import bpy

    names = [name for name in bpy.context.preferences.addons.keys()
             if name.split(".")[-1] == "mpfb"]
    if len(names) != 1:
        raise RuntimeError("Enable exactly one MPFB extension")
    services = import_module(names[0] + ".services")
    macro = macro_parameters(parameters, services.TargetService.get_default_macro_info_dict())
    human = services.HumanService.create_human(
        mask_helpers=True, detailed_helpers=True, extra_vertex_groups=True,
        feet_on_ground=True, scale=0.1, macro_detail_dict=macro)
    if human is None or human.type != "MESH":
        raise RuntimeError("MPFB did not return a mesh")
    human.name = "Human3D"
    bpy.context.view_layer.update()
    # Height is deliberately not calibrated yet: helper geometry and evaluated
    # surface landmarks need validation before enforcing a physical dimension.
    human["human3d_requested_height_cm"] = parameters.height_cm
    human["human3d_height_calibrated"] = False
    return human
