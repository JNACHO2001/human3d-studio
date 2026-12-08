# Preliminary upstream audit

Evidence reviewed 2026-12-08; not a runtime compatibility test.
- MPFB2 master manifest declares 2.0.18 and Blender >=4.2: https://github.com/makehumancommunity/mpfb2/blob/master/src/mpfb/blender_manifest.toml
- MPFB2 code GPLv3-or-later; bundled assets CC0; upstream disclaims restrictions on generated output. Audit external assets separately: https://github.com/makehumancommunity/mpfb2/blob/master/LICENSE.md
- MPFB MCP requires Blender >=5.0, Python >=3.10, MPFB2 and system assets. Bridge and server must share checkout. Loopback port 9877, explicit start, named commands: https://github.com/makehumancommunity/mpfb-mcp/blob/master/INSTALL.md
- General MCP manifest declares 2.5.0, Python >=3.10, GPL-3.0-or-later; README says <=2.3.4 MIT. Disable telemetry and review arbitrary execution before enabling: https://github.com/ahujasid/mcp-for-blender/blob/main/pyproject.toml and https://github.com/ahujasid/mcp-for-blender

Decision: prioritize MPFB2 and MPFB MCP; defer general MCP and third-party skills until reviewed. Select supported Blender LTS >=5.0 after release verification. Exact commits, MPFB MCP license, asset inventory and runtime tests remain pending. No upstream code copied.
