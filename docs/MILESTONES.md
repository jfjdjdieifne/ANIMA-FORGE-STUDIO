# Production Milestones

## M0 — Repository and runtime foundation
- Repository structure and character identity contract.
- Blender add-on loads without errors.
- Runtime report returns Blender version and render configuration.
- No claim of character animation capability yet.

## M1 — Interactive Blender control prototype
- A test humanoid control rig (clearly labelled proxy, not the final hero/heroine).
- Selectable body controls and IK hands/feet.
- Manual posing in viewport.
- Timeline keyframes and playback.
- Render a short MP4 proving a limb moves through distinct poses.
- Validate actual Blender runtime on the target machine.

## M2 — Hero and heroine model production
- Build models from the supplied references; preserve identity.
- Review turnarounds before finalizing hidden geometry.
- Rig body, fingers, face, eyes, and hair.
- Produce turntable and deformation test renders.

## M3 — Motion and performance system
- Walk, run, turn, sit, reach, grasp, fall, and interaction primitives.
- Motion metadata and compatibility constraints.
- Facial performance and gaze tracks.
- Secondary motion for hair and clothing.

## M4 — AI Director
- Scene description schema.
- Deterministic command API for poses, keyframes, constraints, camera, lighting, and render.
- Arena uses the same controls as a human operator.
- Validation and correction loop based on rendered previews.

## M5 — Production export
- Editable .blend scene and character assets.
- PNG/EXR frame sequence.
- MP4 output.
- Reproducible render settings and asset manifest.

## Quality gate

Every milestone requires both automated checks and a visual artifact. Unit tests alone never establish animation quality. Do not mark a milestone complete without a real Blender execution log and inspectable render output.
