# LofiBot Design

**Your cast. Your world. Roll the opening.**

[English](README.md) · [简体中文](README.zh-CN.md) · [Live showcase](https://lofisu.github.io/lofibot-design/) · [Star on GitHub](https://github.com/LofiSu/lofibot-design)

[![LofiBot Design Night Sprint banner](examples/banners/assets/night-sprint.png)](https://lofisu.github.io/lofibot-design/banners/)

Three open-source Agent Skills for building **rounded chibi GIFs, pixel-art avatar GIFs, and brand banners**. Turn original characters into reaction stickers and bot status animations, or use your own wordmark and palette to build a family of README headers.

## The showcase

Four characters, two art styles, and **800 downloadable GIFs**. The *Bocchi the Rock!* collection turns the same cast into rounded stickers and pixel sprites. Pick a scene below to see what each style can do.

### 01 · Meet the band

| Style | Hitori | Nijika | Ryo | Ikuyo |
| --- | --- | --- | --- | --- |
| [Rounded chibi](https://lofisu.github.io/lofibot-design/) | <img src="docs/previews/hitori-startled.gif" alt="Rounded chibi · Hitori" width="128"> | <img src="docs/previews/nijika-working.gif" alt="Rounded chibi · Nijika" width="128"> | <img src="docs/previews/ryo-thinking.gif" alt="Rounded chibi · Ryo" width="128"> | <img src="docs/previews/ikuyo-cheer.gif" alt="Rounded chibi · Ikuyo" width="128"> |
| [Pixel art](https://lofisu.github.io/lofibot-design/pixel/) | <img src="docs/previews/pixel/hitori-startled.gif" alt="Pixel art · Hitori" width="128"> | <img src="docs/previews/pixel/nijika-working.gif" alt="Pixel art · Nijika" width="128"> | <img src="docs/previews/pixel/ryo-thinking.gif" alt="Pixel art · Ryo" width="128"> | <img src="docs/previews/pixel/ikuyo-cheer.gif" alt="Pixel art · Ikuyo" width="128"> |

### 02 · From rehearsal to encore

[Play the interactive stage](https://lofisu.github.io/lofibot-design/) to switch scenes across all four characters at once.

| First beat | Duet | Chorus | Encore |
| --- | --- | --- | --- |
| <img src="https://lofisu.github.io/lofibot-design/hitori-opening.gif" alt="First beat" width="128"> | <img src="https://lofisu.github.io/lofibot-design/nijika-duet.gif" alt="Duet" width="128"> | <img src="https://lofisu.github.io/lofibot-design/ryo-chorus.gif" alt="Chorus" width="128"> | <img src="https://lofisu.github.io/lofibot-design/ikuyo-encore.gif" alt="Encore" width="128"> |

### 03 · Give your bot a face for every state

A miniature task lifecycle for chatbots and agent dashboards. The same character can acknowledge a request, show its progress, flag a snag, and celebrate the result.

| Task received | Working | Blocked | Done |
| --- | --- | --- | --- |
| <img src="https://lofisu.github.io/lofibot-design/pixel/hitori-received.gif" alt="Task received" width="128"> | <img src="https://lofisu.github.io/lofibot-design/pixel/hitori-working.gif" alt="Working" width="128"> | <img src="https://lofisu.github.io/lofibot-design/pixel/hitori-blocked.gif" alt="Blocked" width="128"> | <img src="https://lofisu.github.io/lofibot-design/pixel/hitori-done.gif" alt="Done" width="128"> |

### 04 · One mascot, six directions

The same LofiBot identity goes from neon streets to pixel arcades and print-inspired posters. Click a banner to open the full-resolution PNG, or [browse all 20 banners](https://lofisu.github.io/lofibot-design/banners/).

| Action poster | Pixel arcade | Ink comic |
| --- | --- | --- |
| [![Action poster](docs/previews/banners/night-sprint.jpg)](https://lofisu.github.io/lofibot-design/banners/night-sprint.png) | [![Pixel arcade](docs/previews/banners/pixel-signal.jpg)](https://lofisu.github.io/lofibot-design/banners/pixel-signal.png) | [![Ink comic](docs/previews/banners/ink-comic.jpg)](https://lofisu.github.io/lofibot-design/banners/ink-comic.png) |

| Neon city | Risograph | Space pop |
| --- | --- | --- |
| [![Neon city](docs/previews/banners/neon-rain.jpg)](https://lofisu.github.io/lofibot-design/banners/neon-rain.png) | [![Risograph](docs/previews/banners/risograph.jpg)](https://lofisu.github.io/lofibot-design/banners/risograph.png) | [![Space pop](docs/previews/banners/cosmic-headphones.jpg)](https://lofisu.github.io/lofibot-design/banners/cosmic-headphones.png) |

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

## Support the project

If you enjoy LofiBot Design, you can [support LofiSu via WeChat](https://github.com/LofiSu/LofiSu/blob/main/Appreciate.md).

<a href="https://github.com/LofiSu/LofiSu/blob/main/Appreciate.md"><img src="https://raw.githubusercontent.com/LofiSu/LofiSu/main/assets/wechat-appreciate.jpg" alt="WeChat QR code for supporting LofiSu" width="320"></a>
