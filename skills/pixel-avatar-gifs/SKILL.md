---
name: pixel-avatar-gifs
description: Design pixel-art anime or bot avatars and export animated GIF packs with crisp sprite edges. Use for retro or low-resolution character reactions, performance loops, sprite atlases, or pixel bot state animations.
---

# Pixel avatar GIFs

Create a cohesive sprite set that stays readable at chat-avatar size.

1. Record the character order and visual anchors. Choose a consistent native pixel grid, a limited palette, a head-to-body ratio and a baseline.
2. Generate pose atlases with one column per character and one row per pose. Keep the same palette, outline thickness, crop and baseline in all atlases. Inspect the visible poses before assigning row numbers.
3. Give each reaction a visible facial expression, gesture or change in silhouette. Use whole-pixel motion for accents. Keep hair ornaments, sparkles and other decoration within the user's requested style.
4. Set `scale` to `nearest`. Follow the [shared manifest format](../anime-avatar-gifs/references/manifest.md) and use the bundled [GIF builder](../anime-avatar-gifs/scripts/build.py). Install this skill alongside `anime-avatar-gifs`; that sibling supplies the shared runtime and gallery template.
5. Verify the count and play representative loops. Look for clipped sprites, frame-to-frame color shifts, interpolation blur and transparency speckles. Use opaque atlas backgrounds when the result should be opaque.

```bash
python3 -m pip install -r ../anime-avatar-gifs/requirements.txt
python3 ../anime-avatar-gifs/scripts/build.py /path/to/kit.json /path/to/output
```

Run from this skill directory with FFmpeg on PATH. Image generation is only needed to make new sprite atlases.
