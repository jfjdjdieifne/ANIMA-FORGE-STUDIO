# Character Identity Lock — v1

## Canonical references

The original full-body images supplied by the user are the identity anchors. The additional character sheet is a supporting reference, not permission to redesign.

### Hero
- Young adult anime-style man.
- Short, textured black hair.
- Dark eyebrows, narrow expressive eyes, trimmed dark beard and moustache.
- Black zip-front jacket, black crew-neck shirt, black trousers.
- White low-top sneakers.
- Lean / athletic proportions as depicted.
- Preserve facial proportions, hairline, beard shape, clothing silhouette, and monochrome outfit.

### Heroine
- Young adult anime-style woman.
- Long, voluminous, wavy dark-brown hair.
- Large brown eyes and delicate anime facial proportions.
- Burgundy/red blazer, cream V-neck blouse, fitted black trousers.
- Brown ankle boots.
- Preserve hair length, wave pattern, face shape, outfit colors, and silhouette.

## Reference hierarchy

1. User-supplied full-body portrait for overall silhouette, proportions, outfit, and color.
2. User-supplied multi-view/expression sheet for visible side/back/three-quarter and face-expression information.
3. Any inferred hidden geometry must be marked as inferred and presented for review.

## Prohibited silent changes

- No changing hair color/style, facial hair, eye color, outfit, footwear, or body proportions.
- No replacing either character with generic stock models.
- No mixing identity features between hero and heroine.
- No accepting a generated turnaround as canonical without user approval.

## Modeling requirements

Create separate meshes/materials for major deforming regions where useful, but avoid visible seams. Use deformation-friendly topology around shoulders, elbows, wrists, hips, knees, ankles, neck, jaw, and fingers. Hair and clothing require secondary-motion strategy. The face needs controllable eyes, brows, jaw, and mouth shapes.

## Acceptance

A model is not approved merely because it resembles the front reference. It must pass:
- front, side, three-quarter, and back review;
- neutral expression and a range of expressions;
- neutral pose plus limb articulation;
- identity consistency under lighting and camera changes;
- deformation checks at shoulders, elbows, hips, knees, hands, and neck.

Record inferred design choices and unresolved mismatches in a review log.
