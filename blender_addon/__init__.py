bl_info = {
    "name": "ANIMA FORGE Studio",
    "author": "ANIMA FORGE",
    "version": (0, 1, 0),
    "blender": (3, 6, 0),
    "location": "View3D > Sidebar > ANIMA",
    "description": "Anime character animation studio bootstrap and validation tools",
    "category": "Animation",
}

import bpy
from bpy.types import Operator, Panel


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
        col.label(text="Studio Bootstrap v0.1")
        col.operator("anima.runtime_report", icon='INFO')
        layout.separator()
        layout.label(text="Scene Setup")
        layout.prop(scene, "frame_start")
        layout.prop(scene, "frame_end")
        layout.prop(scene.render, "fps")
        layout.separator()
        layout.label(text="Character assets: not installed", icon='ERROR')
        layout.label(text="Rigging and AI control: upcoming")
        layout.label(text="No placeholder rig is presented as production-ready.")


classes = (
    ANIMA_OT_runtime_report,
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
