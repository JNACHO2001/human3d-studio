---
name: blender-quality
description: Validate Blender human meshes, shape keys and GLB exports before claiming success.
---
# Workflow
Inspect the scene and record Blender version. Preserve a neutral master and vertex correspondence. Use native bpy and BMesh APIs. Test neutral, individual extremes and combinations; inspect intersections, normals and degenerate geometry. Export a disposable GLB and validate with Khronos glTF Validator; reimport and compare morph names, weights and geometry. Report actual results and limitations. Never claim a visual or runtime test passed without evidence.
References: https://docs.blender.org/api/current/ and https://github.com/KhronosGroup/glTF-Validator
