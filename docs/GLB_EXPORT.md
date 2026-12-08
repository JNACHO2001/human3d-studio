# GLB diagnostic export

Run after generating a BLEND:
```powershell
blender --background artifacts/first.blend --python-exit-code 1 --python scripts/export_human_glb.py -- --output artifacts/first.glb
```

The exporter selects the human only and preserves native shape keys by disabling modifier application. This can expose MPFB helper geometry; this file is for diagnostics, not production. Next implement a consistent visible-surface remapping across the Basis and every shape key. MPFB macro combinations are not yet simplified into independent user-facing morphs. Inspector checks GLB container and morph counts; it is not Khronos validation and does not establish geometric accuracy. Runtime test pending.
