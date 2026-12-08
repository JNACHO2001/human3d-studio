"""Run inside Blender: blender --background --python-exit-code 1 --python scripts/blender_smoke.py."""
import json
import bpy


def main():
    if bpy.app.version < (5, 0, 0):
        raise RuntimeError('Blender >=5.0 required for planned MPFB bridge')
    addons = list(bpy.context.preferences.addons.keys())
    mpfb = [name for name in addons if name.split('.')[-1] == 'mpfb']
    if not mpfb:
        raise RuntimeError('MPFB extension is not enabled')
    print(json.dumps({'blender': bpy.app.version_string, 'mpfb_addons': mpfb, 'status': 'environment_ready'}))


if __name__ == '__main__':
    main()
