# MPFB adapter — experimental

Source reviewed at v2.0.17: https://github.com/makehumancommunity/mpfb2/blob/v2.0.17/src/mpfb/ui/new_human/newhuman/operators/createhuman.py and https://github.com/makehumancommunity/mpfb2/blob/v2.0.17/docs/services/targetservice.md.

Maps volume to MPFB weight (visual proxy only), muscularity to muscle. Other regional controls reject non-neutral values explicitly. Height is recorded but NOT applied or calibrated. Extension namespace discovered from enabled Blender preferences. Run with MPFB enabled in a disposable Blender session:

```powershell
blender --background --python-exit-code 1 --python scripts/generate_human.py -- --output artifacts/first.blend --volume 0.65 --muscle 0.8
```

This is a proposed integration, not runtime verified. No GLB export yet: helper geometry, topology and morph preservation must be tested first. Pure Python mapping tests do not validate actual geometry. No personal photos or assets included.
