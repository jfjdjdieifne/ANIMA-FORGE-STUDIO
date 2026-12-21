bl_info = {
    "name": "ANIMA FORGE Studio",
    "author": "ANIMA FORGE",
    "version": (0, 2, 0),
    "blender": (3, 6, 0),
    "location": "View3D > Sidebar > ANIMA",
    "description": "Anime character animation studio and deterministic AI scene-plan runner",
    "category": "Animation",
}

import bpy
import sys
from pathlib import Path

# Make the repository's sibling packages (anima_core/) importable when this
# add-on is installed from a cloned repository folder.
_REPO_ROOT = str(Path(__file__).resolve().parents[1])
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from bpy.types import Operator, Panel
from bpy.props import StringProperty
from bpy_extras.io_utils import ImportHelper


class ANIMA_OT_runtime_report(Operator):
    bl_idname = "anima.runtime_report"
    bl_label = "Check Studio Runtime"
    bl_description = "Report Blender version, render engine, frame rate, and output settings"

    def execute(self, context):
        scene = context.scene
        message = (
            f"Blender {bpy.app.version_string} | "
            f"Engine: {scene.render.engine} | "
            f"FPS: {scene.render.fps} | "
            f"Frames: {scene.frame_start}-{scene.frame_end} | "
            f"Resolution: {scene.render.resolution_x}x{scene.render.resolution_y}"
        )
        self.report({'INFO'}, message)
        print("[ANIMA FORGE]", message)
        return {'FINISHED'}


class ANIMA_OT_execute_plan(Operator, ImportHelper):
    bl_idname = "anima.execute_plan"
    bl_label = "Run AI Scene Plan"
    bl_description = "Execute a validated ANIMA FORGE JSON scene plan"
    filename_ext = ".json"
    filter_glob: StringProperty(default="*.json", options={'HIDDEN'})

    def execute(self, context):
        try:
            from anima_core.command_api import execute_plan_file
            result = execute_plan_file(self.filepath)
            self.report({'INFO'}, f"Plan complete: {len(result['completed_commands'])} commands")
            print("[ANIMA FORGE] Scene plan result:", result)
            return {'FINISHED'}
        except Exception as exc:
            self.report({'ERROR'}, f"Scene plan failed: {exc}")
            print("[ANIMA FORGE] Scene plan error:", repr(exc))
            return {'CANCELLED'}


class ANIMA_PT_main(Panel):
    bl_label = "ANIMA FORGE"
    bl_idname = "ANIMA_PT_main"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "ANIMA"

    def draw(self, context):
        layout = self.layout
        scene = context.scene
        col = layout.column(align=True)
        col.label(text="Studio Bootstrap v0.2")
        col.operator("anima.runtime_report", icon='INFO')
        col.operator("anima.execute_plan", icon='PLAY')
        layout.separator()
        layout.label(text="Scene Setup")
        layout.prop(scene, "frame_start")
        layout.prop(scene, "frame_end")
        layout.prop(scene.render, "fps")
        layout.separator()
        layout.label(text="Character assets: not installed", icon='ERROR')
        layout.label(text="Rig controls require approved character rigs")
        layout.label(text="AI plans use an allow-listed command API")


classes = (
    ANIMA_OT_runtime_report,
    ANIMA_OT_execute_plan,
    ANIMA_PT_main,
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
