---
name: anime-avatar-gifs
description: Design rounded chibi or sticker-style anime avatars and export reaction GIFs, bot states, or searchable animation previews. Use pixel-avatar-gifs when the requested style is pixel art.
---

# Rounded chibi avatar GIFs

Turn character references into a consistent cast, reusable hand-drawn poses, and timed GIFs.

1. Establish character IDs, visual anchors, target style and size, and the intended action count per character. Infer reversible defaults from the request. For a large pack, prioritize silhouette, pose readability at avatar size, and actions the user can tell apart at a glance.
2. With an image generation tool available, make pose atlases with characters in columns and poses in rows. Use one common reference sheet for additional atlases. Specify the same order, proportions, baseline, palette, crop and margins every time. For one character, use a single-column atlas. If the user provides adequate atlases, start from those.
3. Inspect each atlas before building. Map rows by the visible action, even if the generator did something different from the prompt. Keep facial expressions and hand changes in the art. For rounded stickers, preserve the face scale, rounded silhouette, line weight and a consistent white sticker outline. Use small translation offsets for accents and beat timing. Keep visual decorations and accessories within the user's constraints.
4. Set `scale` to `smooth` and define a manifest using [the manifest format](references/manifest.md). Give each GIF a readable label and a distinct pose sequence or timing. Use brief holds for reactions and longer pauses for idle loops. Play completion or alert cues once when that matches their intended use.
5. Run the included builder and open the preview. Sample visually different actions from every character, verify identity and framing across atlas boundaries, and check the exported count against the request. Give the user the preview and GIF files or a ZIP. Publish only when requested.

```bash
python3 -m pip install -r requirements.txt
python3 scripts/build.py /path/to/kit.json /path/to/output
```

FFmpeg must be on PATH. The exporter works offline once the sprite atlases exist. Keep external references in the product's source credits and document the scope of the license when publishing example art.
