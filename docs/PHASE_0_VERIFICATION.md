# Phase 0 verification — 2026-12-08

## Verified documentation
- Blender 5.2.5 LTS published November 24, 2026; 5.2 support until July 2028: https://www.blender.org/releases/5-2/
- MPFB2 v2.0.17 published release, manifest minimum Blender 4.2, GPL-3.0-or-later: https://github.com/makehumancommunity/mpfb2/blob/v2.0.17/src/mpfb/blender_manifest.toml (manifest blob f89e50fb8f8614a2246129e2b080dd8cb0f15926).
- MPFB bundled assets CC0, code GPL; external packs require independent review: https://github.com/makehumancommunity/mpfb2/blob/master/LICENSE.md
- MPFB MCP LICENSE contains GPLv3; source-only installation, Blender >=5.0, external Python >=3.10, bridge and server from same checkout, default loopback 9877: https://github.com/makehumancommunity/mpfb-mcp/blob/master/INSTALL.md and https://github.com/makehumancommunity/mpfb-mcp/blob/master/LICENSE

## Decision
Candidate baseline Blender 5.2.5 + MPFB2 2.0.17; Python 3.12 external venv proposed. General MCP and external skills deferred, not approved. MCP optional for runtime. No third-party code copied. Distribution license for integrated software remains to be decided.

## Runtime gates (BLOCKED / NOT RUN)
Current execution environment has neither blender executable nor bpy module. No access to user's workstation. Pin full MCP commit and inventory system assets before installation. Run scripts/blender_smoke.py, then upstream MCP unit tests, status and create-human checks in disposable scene. Validate BLEND/GLB export and morph round-trip in Phase 1. Record actual logs and versions. Phase 0 documentary baseline ready; runtime exit gate remains open. Do not merge as verified runtime or claim compatibility proven.
