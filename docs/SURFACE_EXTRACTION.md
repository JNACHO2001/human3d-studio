# Body surface extraction

MPFB v2.0.17 HumanService.create_human uses a MASK modifier named Hide helpers, vertex_group body: https://github.com/makehumancommunity/mpfb2/blob/v2.0.17/src/mpfb/services/humanservice.py.

The new extractor retains faces entirely within the body group and remaps all relative shape keys using the same source indices. Preserves UV coordinates, material slots and smooth flags. Master is untouched. This is intentionally limited to unrigged, unanimated meshes; custom normals, skin weights and drivers are not supported. Mask-equivalence and visual fidelity need Blender testing. No runtime compatibility claims.
