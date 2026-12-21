# Canonical Reference Asset Manifest

## Source-of-truth references

The canonical references are the three images the user uploaded directly in the ANIMA FORGE conversation:
1. Hero full-body illustration: young man with short black hair and trimmed beard, black jacket and shirt, black trousers, white sneakers.
2. Heroine full-body illustration: young woman with long wavy dark-brown hair, burgundy blazer, cream blouse, black trousers, brown ankle boots.
3. Combined character sheet: heroine front / side / three-quarter / back views and facial expressions, plus male facial reference views.

**Important correction:** These images have NOT yet been committed as binary files to this repository. No filenames, dimensions, or cryptographic hashes are asserted here because the original attachment bytes were not available to the GitHub file-writing operation. The images displayed by generic image-search previews are not the user's references and must never be used as substitutes.

## Handling rules

- Treat the exact user-uploaded images in the conversation as the canonical visual references.
- Do not substitute stock, search-result, or unrelated generated images.
- Do not overwrite, crop destructively, or edit the canonical source images.
- Once the exact original image files are available as files, copy them unchanged into a dedicated reference-assets directory and record verified SHA-256 hashes and dimensions using a real file inspection.
- Derived crops, turnarounds, textures, and model renders must be stored separately and labelled as derivatives.
- The male and female identities must remain separate.
- The multi-view sheet supplements the two full-body references; it does not authorize redesign.
- Any hidden geometry inferred for 3D reconstruction must be documented and reviewed before approval.
