# Blender Bootstrap Installation

## Current tested scope

The add-on source and scene-plan command layer are committed. They have not yet been executed inside a real Blender process in this environment. Do not treat this document as proof that the add-on is already installed or that a character rig exists.

## Install

1. Install Blender 4.x (the add-on declares compatibility from Blender 3.6).
2. Clone or download this entire repository as one folder. Keep `blender_addon/` and `anima_core/` as siblings.
3. In Blender, open Edit > Preferences > Add-ons > Install from Disk.
4. Select the add-on package file `blender_addon/__init__.py` if your Blender version accepts package-file installation, or copy the complete `blender_addon` directory into the Blender scripts/addons directory.
5. Enable **ANIMA FORGE Studio**.
6. In the 3D Viewport press N and open the **ANIMA** tab.
7. Run **Check Studio Runtime** first.

If installed as a copied add-on directory, ensure the repository root is also available to Python so the sibling `anima_core` package can be imported. The add-on attempts to add the repository root to sys.path when run from the cloned repository layout.

## AI scene plan

- Use `ai_director/scene_plan.schema.json` as the v1 format contract.
- Open the ANIMA tab and click **Run AI Scene Plan**.
- Select a JSON plan.
- Commands are allow-listed; arbitrary Python and shell commands are not accepted.

The sample `ai_director/examples/heroine_arm_raise.json` is intentionally a rig integration test. It requires an approved armature named `ANIMA_HEROINE_RIG` and a pose bone named `hand_ik.R`. It will fail clearly until those assets exist.

## Current blockers

- The hero and heroine 3D meshes and production rigs are not built yet.
- The original uploaded reference images are fingerprinted in `characters/REFERENCE_ASSET_MANIFEST.md`, but their binary files have not yet been committed to this repository.
- A Blender runtime smoke test and actual rendered output are still required.
- Arena can only operate Blender directly if Blender is installed and executable in Arena's runtime. Otherwise Arena can author scene plans and the user must run Blender in an available desktop environment.
