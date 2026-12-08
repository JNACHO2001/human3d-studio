# Quality gates

- Mesh: finite coordinates, no unintended duplicate vertices or degenerate faces, consistent normals, expected topology and vertex correspondence across morphs.
- Morphs: neutral, extremes and combinations; inspect self-intersections and anatomical plausibility.
- Measurements: defined landmarks and units, synthetic tests, report absolute error; 1 cm is an exploratory target, not a guarantee.
- Photo: calibrated camera, silhouette overlap and held-out views; report uncertainty and obtain consent.
- Animation: test shoulder, elbow, hip and knee poses; check skinning and corrective shapes.
- Export: Khronos glTF Validator zero errors, morph names and values survive round-trip; compare geometry and materials.
- Performance: benchmark on specified hardware; initial targets 20–60k triangles and 30 FPS, subject to evidence.
- CI: pure Python tests and Blender headless integration tests; no pass claims until executed.