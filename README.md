# ANIMA FORGE STUDIO

An anime-focused character animation studio built on Blender. The goal is a usable desktop studio where a human or AI director can pose characters, animate body and face controls, direct scenes, and render editable projects and MP4 output.

## Character identity lock

The two uploaded full-body illustrations are the canonical visual references:
- **Hero**: short black hair, trimmed beard, black jacket, black shirt, black trousers, white sneakers.
- **Heroine**: long wavy dark-brown hair, burgundy blazer, cream blouse, black trousers, brown ankle boots.

The supplied character sheet is an additional reference, especially for the heroine's front / side / three-quarter / back views and facial expressions, plus the male facial reference heads. Do not redesign, recolor, change clothing, or silently substitute either character. Any reconstruction detail not visible in the references must be documented as an inferred design choice and reviewed.

## Product principles

1. Blender is the animation and rendering core; do not reinvent a 3D engine.
2. The studio must support both direct manual interaction and deterministic AI control through the same command layer.
3. The user must be able to select and manipulate individual controls, including fingers, limbs, head, gaze, and facial expression.
4. Motion is editable on a timeline with keyframes, interpolation, reusable actions, constraints, and scene-level camera control.
5. Deliver real .blend projects, rendered frame sequences, and MP4 files.
6. A passing Python test is not proof of animation quality. Every milestone needs a rendered visual review.
7. Do not claim the supplied 2D images are already rigged 3D characters. Modeling, topology, rigging, facial controls, and look development are separate production tasks.
8. Keep the characters' identity references immutable. Store derived models and revisions separately.

## Planned architecture

- blender_addon/: in-Blender studio interface and operators.
- anima_core/: scene, character, animation, and render orchestration.
- ai_director/: natural-language scene plan schema and deterministic command adapter.
- characters/: source references, model specifications, and later approved .blend character assets.
- motion_library/: reusable motion clips and metadata.
- tests/: schema, Blender integration, and render validation.
- docs/: production standards and acceptance criteria.

## Current status

**Foundation only — not a finished animation studio.** This repository starts with the production contract and a Blender add-on bootstrap. The next milestone is a Blender runtime check and a real interactive control prototype. Character models are not yet built.

## Runtime

Blender must be installed in the environment that performs modeling and rendering. Arena can author scripts and scene plans, but it cannot render through a Blender installation that is not available to its execution environment. Google Drive can store project assets; it is not a render machine.

## License

Project code: MIT. Character reference images and any generated character models are project assets; do not redistribute them or assume their source-image license is MIT.
