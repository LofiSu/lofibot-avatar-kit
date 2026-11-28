# Atlas and action manifest

Save the JSON manifest beside its atlases. Paths resolve from the manifest. Every atlas has one column per character, left to right in manifest order. The number of uniformly sized rows may vary by atlas. Keep full sprites inside their cells with margin for motions.

```json
{
  "title": "Studio Bots",
  "lang": "en",
  "size": 192,
  "scale": "nearest",
  "characters": [{"id": "lead", "name": "Lead"}],
  "atlases": [{"file": "portraits.png", "rows": 2}],
  "actions": {
    "idle": {
      "category": "Everyday",
      "label": "Blink",
      "loop": true,
      "frames": [[0, 1.2], [1, 0.15], [0, 0.4]]
    }
  }
}
```

- Character and action IDs use lowercase ASCII letters, digits and hyphens, with an alphanumeric first character.
- Frame indices are zero-based, in atlas order. Row indices continue across atlases. A string such as `"0u"` shifts the pose slightly up. Suffixes `l`, `r`, and `d` shift left, right and down.
- Frame durations are in seconds and quantized to the export's 20 fps. Use at least two different poses or positions per GIF. `loop: false` plays once.
- `size` is square GIF resolution, 32 to 1024. `nearest` preserves pixel edges and `smooth` suits line art. Use transparent or opaque atlases consistently.
- `lang: "zh-CN"` localizes preview controls to Chinese. Other values use English controls. Names, action categories and labels come from the manifest.
- The builder writes `index.html` and `<character>-<action>.gif` into the output directory. Use a fresh output directory when changing the manifest.

The project repository includes the [400-GIF example](../../../examples/bocchi-chibi/kit.json).

Optional preview fields include `brand`, `subtitle`, `tagline`, `credit`, and an HTTPS `source_url`. A character can supply `color` as a six-digit hex accent for the gallery. The builder extracts still posters from the first action, so the header is stationary while the GIFs play in the gallery.

To link two galleries on the same site, optionally set `related_gallery` to an object with a `label` and a relative `href`. Use a directory such as `pixel/` from the root or `../` to link back from a subdirectory.

Set `poster_cutout` to `true` for flat-color atlas backgrounds when you want the hero illustrations cut out. It only affects the still hero images. The animated GIFs and still playback previews retain their original backgrounds.
