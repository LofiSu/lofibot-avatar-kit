# LofiBot Avatar Kit

An Agent Skill and offline GIF builder for designing animated avatars for any anime character or cast. Draw reusable key poses, then build reactions, performance loops and bot status animations from one manifest.

## Bocchi the Rock! demo

**[Open the live gallery](https://lofisu.github.io/lofibot-avatar-kit/)** to browse 400 GIFs, compare the four characters, and download any animation. The previews below were rendered with the included builder.

| Hitori · surprised | Nijika · performing | Ryo · thinking | Kita · cheering |
| --- | --- | --- | --- |
| ![Hitori startled](docs/previews/hitori-startled.gif) | ![Nijika performing](docs/previews/nijika-working.gif) | ![Ryo thinking](docs/previews/ryo-thinking.gif) | ![Kita cheering](docs/previews/ikuyo-cheer.gif) |

## Use the skill

Copy [`anime-avatar-gifs/`](anime-avatar-gifs/) into your agent's skills directory, then invoke **$anime-avatar-gifs** with a character, visual references and the animation set you want. In Codex, a repo-local install belongs in `.agents/skills/anime-avatar-gifs/`.

The skill guides illustration and pose planning. The builder takes the resulting image grids and a JSON manifest, then renders GIFs and a searchable, self-contained gallery. It supports arbitrary cast sizes, single-play reactions and loops, and pixel or smooth scaling.

## Rebuild the demo

Requires Python 3.9+ and FFmpeg.

```bash
python3 -m pip install -r anime-avatar-gifs/requirements.txt
python3 anime-avatar-gifs/scripts/build.py examples/bocchi/kit.json dist
```

Open `dist/index.html` locally. To supply a different cast, follow the [manifest format](anime-avatar-gifs/references/manifest.md).

## Credits

The sample is fan art based on *Bocchi the Rock!* by Aki Hamaji. Visual reference [四色乐队插画](https://www.pixiv.net/artworks/119328695) and timing reference [表情 GIF 合集](https://www.bilibili.com/opus/726412551997358104). The example includes the generated atlases and manifest so it can be rebuilt offline.

The skill, builder and gallery template are [MIT licensed](LICENSE). Rights to the original characters and referenced art remain with their respective rights holders.
