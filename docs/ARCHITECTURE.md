# Architecture

Core: deterministic Python geometry and measurement logic; Blender adapter runs inside Blender using bpy and BMesh. MPFB2 provides candidate base meshes and morph data. Keep Blender-specific imports outside pure numerical modules. Use explicit units and stable vertex indexing. Optional MCP adapters and agent skills are development tools, not runtime dependencies.

Photo fitting: calibrated front/side silhouettes and landmarks, OpenCV, numerical optimization with regularization. Single-image depth is ambiguous. Optional pretrained landmark detector only after evaluation. Preserve original geometry and store parameter sets separately. Never infer actual muscle mass from appearance.

Export: editable BLEND master, GLB with morph targets and supported skinning/materials; validate round-trip. No unrelated application integrations.