# Windows local validation

Use a local Codex session in VS Code opened at this repository. This chat cannot remotely control a workstation. Keep the workspace sandbox and approval prompts enabled; no remote desktop, public MCP ports, administrator shell or shared credentials are required.

## Setup
1. Install Git, VS Code and the official Codex extension. Sign in through its UI. Install official Blender 4.5.3 LTS (the verified CI baseline); update the NVIDIA driver from NVIDIA if necessary.
2. Clone the repository and switch to phase-1/parametric-core. If already cloned, fetch and fast-forward only after checking local changes. Run nvidia-smi in PowerShell.
3. In Blender Preferences > Get Extensions, install MPFB 2.0.17 from a verified package or build the pinned source commit 80919fa4682335c41847f761a4d79dcad4124732 using Blender's extension CLI. Save preferences and verify the enabled version. CI has tested the bundled base mesh and targets; additional system assets are not required for this initial test.
4. From repository root run scripts/validate_local.ps1 with the actual Blender executable path. It generates a unique local artifacts folder and stops on failure. Do not commit generated models, photos, secrets or personal data.
5. Open generated BLEND and previews in Blender, inspect silhouette, face, hands, feet, seams and deformation. Check the GLB separately. For GPU, Preferences > System > Cycles Render Devices > OptiX, select RTX 4050; in a disposable scene set Cycles device to GPU Compute. Workbench previews are not an OptiX benchmark.
6. Ask local Codex to inspect AGENTS.md and docs, execute tests, record versions and results, and make small commits on the existing branch after checking diffs. Keep phase gates open until evidence exists. No automatic merge to main.

## Local agent task
Read AGENTS.md, docs/PHASE_1_EVIDENCE.md and this file. Verify Git status, Blender version, MPFB version and GPU. Run the local validation script. Inspect actual previews and report any defects. Do not claim visual inspection if images cannot be viewed. Do not expose local services, install unrelated software or access outside workspace without approval. Do not train models. Use conventional technical commit messages without added AI signatures. Do not publish personal data or generated assets. Once phase 1 acceptance is documented, propose phase 2 stable morph controls.

## Current evidence
Run 48162695154 and general CI at commit 2da470d1 succeeded. Download https://github.com/JNACHO2001/human3d-studio/actions/runs/48162695154/artifacts/16220295522 . Automated previews generated; human visual review and dimension calibration remain open. MCP is optional and not yet installed; MPFB MCP requires Blender >=5.0 and a separate compatibility test. Do not expose port 9877 outside loopback.
