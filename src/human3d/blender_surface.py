"""Extract MPFB body surface without mutating the master mesh."""
from .topology import surface_indices


def copy_body_surface(source):
    import bpy

    group = source.vertex_groups.get("body")
    if group is None:
        raise RuntimeError("Expected MPFB body vertex group")
    if source.parent or any(m.type != "MASK" for m in source.modifiers):
        raise RuntimeError("Only unrigged MPFB meshes with mask modifiers are supported")
    if any(m.vertex_group != "body" or m.invert_vertex_group or m.use_smooth
           for m in source.modifiers):
        raise RuntimeError("Unsupported mask configuration")
    threshold = max((m.threshold for m in source.modifiers), default=0.0)
    allowed = {v.index for v in source.data.vertices
               if any(g.group == group.index and g.weight > threshold for g in v.groups)}
    faces = [tuple(p.vertices) for p in source.data.polygons]
    ids, compact, face_ids = surface_indices(faces, allowed)
    keys = source.data.shape_keys
    if keys and (not keys.use_relative or keys.animation_data or
                 any(k.vertex_group for k in keys.key_blocks)):
        raise RuntimeError("Only unanimated relative keys without vertex masks supported")
    basis = keys.reference_key.data if keys else source.data.vertices
    mesh = bpy.data.meshes.new("Human3D_Surface")
    obj = bpy.data.objects.new("Human3D_Surface", mesh)
    try:
        mesh.from_pydata([tuple(basis[i].co) for i in ids], [], compact)
        mesh.update()
        bpy.context.collection.objects.link(obj)
        obj.matrix_world = source.matrix_world.copy()
        for mat in source.data.materials:
            mesh.materials.append(mat)
        for poly, old_id in zip(mesh.polygons, face_ids):
            old = source.data.polygons[old_id]
            poly.material_index = old.material_index
            poly.use_smooth = old.use_smooth
        for layer in source.data.uv_layers:
            dest = mesh.uv_layers.new(name=layer.name)
            for poly, old_id in zip(mesh.polygons, face_ids):
                old = source.data.polygons[old_id]
                for new_loop, old_loop in zip(poly.loop_indices, old.loop_indices):
                    dest.data[new_loop].uv = layer.data[old_loop].uv
        if keys:
            mapping = {}
            for key in keys.key_blocks:
                new = obj.shape_key_add(name=key.name, from_mix=False)
                for j, old_id in enumerate(ids):
                    new.data[j].co = key.data[old_id].co
                new.slider_min = key.slider_min
                new.slider_max = key.slider_max
                new.value = key.value
                new.mute = key.mute
                mapping[key.name] = new
            for key in keys.key_blocks:
                mapping[key.name].relative_key = mapping[key.relative_key.name]
        return obj
    except Exception:
        bpy.data.objects.remove(obj, do_unlink=True)
        bpy.data.meshes.remove(mesh)
        raise
