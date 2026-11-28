# LofiBot Design

**Give characters motion. Give brands a look to remember.**

[English](README.md) · [简体中文](README.zh-CN.md) · [Live showcase](https://lofisu.github.io/lofibot-design/) · [Star on GitHub](https://github.com/LofiSu/lofibot-design)

[![LofiBot Design banner sample with a cobalt-blue mascot in a music studio](examples/banners/assets/lofi-studio.png)](https://lofisu.github.io/lofibot-design/banners/)

Three open-source Agent Skills for building **rounded chibi GIFs, pixel-art avatar GIFs, and brand banners**. Turn original characters into reaction stickers and bot status animations, or use your own wordmark and palette to build a family of README headers.

## See it in motion

The **Bocchi the Rock!** showcase has four characters and 100 actions per style, for **800 downloadable GIFs**. Play six scenes on the interactive stage, or search the full gallery by action.

| Style | GIF samples | Explore |
| --- | --- | --- |
| Rounded chibi | ![Hitori startled, rounded chibi GIF](docs/previews/hitori-startled.gif) ![Nijika performing, rounded chibi GIF](docs/previews/nijika-working.gif) ![Ryo thinking, rounded chibi GIF](docs/previews/ryo-thinking.gif) ![Ikuyo cheering, rounded chibi GIF](docs/previews/ikuyo-cheer.gif) | [Q-style gallery](https://lofisu.github.io/lofibot-design/) |
| Pixel art | ![Hitori startled, pixel GIF](docs/previews/pixel/hitori-startled.gif) ![Nijika performing, pixel GIF](docs/previews/pixel/nijika-working.gif) ![Ryo thinking, pixel GIF](docs/previews/pixel/ryo-thinking.gif) ![Ikuyo cheering, pixel GIF](docs/previews/pixel/ikuyo-cheer.gif) | [Pixel gallery](https://lofisu.github.io/lofibot-design/pixel/) |

The [banner gallery](https://lofisu.github.io/lofibot-design/banners/) includes **20 downloadable PNG examples**, from retro consoles to music studios and city nights.

## Three skills, one pack

| Skill | What it makes | Try asking |
| --- | --- | --- |
| [`$anime-avatar-gifs`](skills/anime-avatar-gifs/SKILL.md) | Rounded stickers, chat reactions, animated bot states | “Make chibi stickers for my three original characters, with idle, greeting, thinking, and done states.” |
| [`$pixel-avatar-gifs`](skills/pixel-avatar-gifs/SKILL.md) | Pixel-art avatars with crisp edges and repeatable motion | “Give each character in my pixel-art band ten expressions and performance loops.” |
| [`$brand-banner`](skills/brand-banner/SKILL.md) | README headers, landing-page hero images, and brand variants | “Use the Orbit Studio wordmark to create three 3:1 README banners with different layouts.” |

Both GIF skills share a [manifest-driven workflow](skills/anime-avatar-gifs/references/manifest.md) for repeatable timing, looping, and exports. The banner skill uses the name, palette, and artwork you provide.

## Install in a Codex project

The [plugin manifest](plugin.json) identifies the bundle. To install the skills in a project, copy them into its `.agents/skills` folder:

```bash
git clone https://github.com/LofiSu/lofibot-design.git
mkdir -p /path/to/your/project/.agents/skills
cp -R lofibot-design/skills/. /path/to/your/project/.agents/skills/
```

## Build the examples locally

Install Python 3.9+ and FFmpeg, then run these commands from the clone:

```bash
python3 -m pip install -r skills/anime-avatar-gifs/requirements.txt
python3 skills/anime-avatar-gifs/scripts/build.py examples/bocchi-chibi/kit.json dist
python3 skills/anime-avatar-gifs/scripts/build.py examples/bocchi/kit.json dist/pixel
```

Open `dist/index.html` or `dist/pixel/index.html`. With the included atlases, the GIF build runs offline. Creating new character art and banners uses an image-generation tool.

## License

The skills, builder, and site templates are [MIT licensed](LICENSE). Existing characters and reference artwork belong to their respective rights holders.

If this helps you bring a character or project to life, [give the repo a star](https://github.com/LofiSu/lofibot-design).
