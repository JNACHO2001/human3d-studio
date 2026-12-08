# Human3D Studio — agent instructions

Independent Blender-first human modeling project. No custom AI training required. Do not integrate unrelated products.

## Workflow
- Work in small branches and reviewed pull requests. Do not merge unvalidated changes.
- Phase 0: audit upstream repositories, licenses, releases, official APIs and reproducible installation. Record exact versions and evidence before integrating.
- Phase 1: generate a human base mesh with MPFB2 and export BLEND and GLB.
- Phase 2: preserve topology and implement regional shape keys, including muscle and volume; validate GLB morphs.
- Phase 3: anthropometric fitting and photo silhouette fitting with OpenCV and numerical optimization; pretrained vision optional.
- Phase 4: rigging, corrective shapes, materials, rendering and optimization.

## Agent roles
Architecture: interfaces and dependency decisions. Blender: bpy, mesh, morphs and rigging. Vision: calibrated image fitting and uncertainty. Integration: MCP and skills, pinned dependencies. QA: reproducible tests and review gates. Roles are instructions, not running agents.

## Mandatory rules
Prefer official Blender APIs and supported LTS releases; verify compatibility before pinning. Keep MCP optional and separate from runtime. Never execute unreviewed third-party scripts. Bind local MCP endpoints to loopback. Do not commit credentials, personal photographs, biometric data or unlicensed assets. Do not claim exact reconstruction from one image or predict physiological outcomes. Preserve vertex correspondence for morphs. Use meters internally and explicit centimeters at interfaces. Validate exported glTF with Khronos validator. Report tests actually executed and blockers; never claim untested features work.

## References
- https://docs.blender.org/manual/en/latest/
- https://docs.blender.org/api/current/
- https://github.com/KhronosGroup/glTF
- https://github.com/KhronosGroup/glTF-Validator
