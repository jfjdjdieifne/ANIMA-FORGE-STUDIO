# AI Control Contract — v1.0

Arena is a director, not a free-form Python executor. It writes a validated scene-plan JSON document and asks the Blender add-on to execute it.

## Execution model

1. Resolve the approved character asset and armature.
2. Read the rig manifest to discover exact control-bone names and supported channels.
3. Produce a scene plan using only allow-listed actions.
4. Validate the plan against ai_director/scene_plan.schema.json.
5. Execute through anima_core.command_api inside Blender.
6. Save the editable .blend project and render preview/output.
7. Inspect the rendered result; revise the plan if motion or identity fails review.

## Safety and determinism

- No arbitrary Python or shell commands are accepted from scene plans.
- Bone names must exist in the target armature.
- Only location, Euler rotation, and scale channels are accepted in v1.
- All numeric transforms must be finite.
- Scene plans are versioned and deterministic.
- A command plan cannot create, replace, or approve character identity assets.
- Rendering and saving are explicit commands.

## Current limitations

- No production hero or heroine armature is present yet.
- The sample plan is a rig integration contract, not a runnable character demo until the required rig exists.
- Manual viewport manipulation remains native Blender functionality; the add-on will expose ANIMA-specific controls as the rig is implemented.
- This command layer does not itself generate character geometry or infer a rig from a 2D image.
