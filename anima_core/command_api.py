"""Safe, deterministic command API for ANIMA FORGE.

This module runs inside Blender's Python runtime. It deliberately exposes a
small allow-listed command vocabulary instead of accepting arbitrary Python.
Character rigs must expose named pose bones; no character asset is bundled yet.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any, Dict, Iterable

import bpy


class AnimaCommandError(RuntimeError):
    pass


ALLOWED_COMMANDS = {
    "set_frame_range",
    "set_bone_pose",
    "keyframe_bone",
    "set_render",
    "save_project",
    "render_animation",
}


def _scene_object(name: str):
    obj = bpy.data.objects.get(name)
    if obj is None:
        raise AnimaCommandError(f"Object not found: {name}")
    return obj


def _armature(name: str):
    obj = _scene_object(name)
    if obj.type != "ARMATURE":
        raise AnimaCommandError(f"Object is not an armature: {name}")
    return obj


def _finite_vector(value: Any, field: str):
    if not isinstance(value, list) or len(value) != 3:
        raise AnimaCommandError(f"{field} must be a 3-number array")
    result = [float(v) for v in value]
    if not all(math.isfinite(v) for v in result):
        raise AnimaCommandError(f"{field} contains a non-finite number")
    return result


def _set_frame_range(scene, args):
    start = int(args["start"])
    end = int(args["end"])
    if start < 1 or end < start or end > 100000:
        raise AnimaCommandError("Invalid frame range")
    scene.frame_start = start
    scene.frame_end = end


def _set_bone_pose(args):
    rig = _armature(str(args["armature"]))
    bone_name = str(args["bone"])
    bone = rig.pose.bones.get(bone_name)
    if bone is None:
        raise AnimaCommandError(f"Pose bone not found: {bone_name}")

    if "location" in args:
        bone.location = _finite_vector(args["location"], "location")
    if "rotation_euler" in args:
        bone.rotation_mode = "XYZ"
        bone.rotation_euler = _finite_vector(args["rotation_euler"], "rotation_euler")
    if "scale" in args:
        scale = _finite_vector(args["scale"], "scale")
        if any(v <= 0 or v > 10 for v in scale):
            raise AnimaCommandError("Bone scale values must be in (0, 10]")
        bone.scale = scale


def _keyframe_bone(args):
    rig = _armature(str(args["armature"]))
    bone_name = str(args["bone"])
    bone = rig.pose.bones.get(bone_name)
    if bone is None:
        raise AnimaCommandError(f"Pose bone not found: {bone_name}")
    frame = int(args["frame"])
    if frame < 1 or frame > 100000:
        raise AnimaCommandError("Invalid keyframe index")
    channels = args.get("channels", ["location", "rotation_euler", "scale"])
    allowed = {"location", "rotation_euler", "scale"}
    if not isinstance(channels, list) or not set(channels).issubset(allowed):
        raise AnimaCommandError("Unsupported keyframe channel")
    for channel in channels:
        bone.keyframe_insert(data_path=channel, frame=frame, group=bone_name)


def _set_render(scene, args):
    if "fps" in args:
        fps = int(args["fps"])
        if fps not in (12, 24, 25, 30, 48, 50, 60):
            raise AnimaCommandError("Unsupported fps value")
        scene.render.fps = fps
    if "resolution" in args:
        res = args["resolution"]
        width, height = int(res[0]), int(res[1])
        if not (320 <= width <= 7680 and 240 <= height <= 4320):
            raise AnimaCommandError("Resolution outside supported safety bounds")
        scene.render.resolution_x = width
        scene.render.resolution_y = height
        scene.render.resolution_percentage = 100
    if "engine" in args:
        engine = str(args["engine"])
        if engine not in {"BLENDER_EEVEE_NEXT", "BLENDER_EEVEE", "CYCLES"}:
            raise AnimaCommandError("Unsupported render engine")
        scene.render.engine = engine


def _save_project(args):
    path = Path(str(args["path"])).expanduser()
    if path.suffix.lower() != ".blend":
        raise AnimaCommandError("Project path must end in .blend")
    path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(path))


def _render_animation(args):
    scene = bpy.context.scene
    output = Path(str(args["output"])).expanduser()
    output.parent.mkdir(parents=True, exist_ok=True)
    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format = "MPEG4"
    scene.render.ffmpeg.codec = "H264"
    scene.render.filepath = str(output)
    bpy.ops.render.render(animation=True)


def execute_plan(plan: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(plan, dict) or plan.get("schema_version") != "1.0":
        raise AnimaCommandError("Expected plan schema_version '1.0'")
    commands = plan.get("commands")
    if not isinstance(commands, list) or len(commands) > 5000:
        raise AnimaCommandError("commands must be a list with at most 5000 entries")

    scene = bpy.context.scene
    completed = []
    handlers = {
        "set_frame_range": lambda a: _set_frame_range(scene, a),
        "set_bone_pose": _set_bone_pose,
        "keyframe_bone": _keyframe_bone,
        "set_render": lambda a: _set_render(scene, a),
        "save_project": _save_project,
        "render_animation": _render_animation,
    }

    for index, command in enumerate(commands):
        if not isinstance(command, dict):
            raise AnimaCommandError(f"Command {index} must be an object")
        action = command.get("action")
        if action not in ALLOWED_COMMANDS:
            raise AnimaCommandError(f"Command {index}: unsupported action {action!r}")
        args = command.get("args", {})
        if not isinstance(args, dict):
            raise AnimaCommandError(f"Command {index}: args must be an object")
        handlers[action](args)
        completed.append({"index": index, "action": action})

    return {
        "status": "success",
        "completed_commands": completed,
        "frame_range": [scene.frame_start, scene.frame_end],
        "fps": scene.render.fps,
    }


def execute_plan_file(filepath: str) -> Dict[str, Any]:
    path = Path(filepath).expanduser()
    if not path.is_file():
        raise AnimaCommandError(f"Plan file does not exist: {path}")
    with path.open("r", encoding="utf-8") as handle:
        plan = json.load(handle)
    return execute_plan(plan)
