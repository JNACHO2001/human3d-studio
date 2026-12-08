# Local setup (manual verification)

1. Install a supported Blender LTS >=5.0 from https://www.blender.org/download/ after checking release availability.
2. Install MPFB through Blender Extensions and enable it. Install the MakeHuman system asset pack following upstream instructions.
3. Run `blender --background --python-exit-code 1 --python scripts/blender_smoke.py` (use absolute executable path on Windows). This checks environment only, not human generation.
4. Record Blender version, extension version and asset licenses. Review and pin MPFB MCP source before installing its bridge and isolated Python server. Follow https://github.com/makehumancommunity/mpfb-mcp/blob/master/INSTALL.md.
5. Keep bridge on loopback and start manually. Verify status and create a disposable human using documented tools before enabling additional MCPs.

Do not execute remote installers blindly. Do not use personal photographs for smoke tests. No installation has been executed by the author of this document.
