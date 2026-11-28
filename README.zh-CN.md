# LofiBot Design

**让角色有动作，让品牌有记忆点。**

[简体中文](README.zh-CN.md) · [English](README.md) · [在线展台](https://lofisu.github.io/lofibot-design/) · [在 GitHub 点 Star](https://github.com/LofiSu/lofibot-design)

[![LofiBot Design 横幅示例，钴蓝色吉祥物置身音乐工作室](examples/banners/assets/lofi-studio.png)](https://lofisu.github.io/lofibot-design/banners/)

一套开源 Agent Skills，用来制作 **圆润 Q 版 GIF、像素头像 GIF 和品牌横幅**。可以把自己的角色做成聊天贴纸和 Bot 状态动图，也能用自己的字标和配色，做出一组风格统一的 README 头图。

## 在线看看效果

《孤独摇滚！》展台有四位角色，每种风格各 100 种动作，共 **800 张可下载的 GIF**。首屏可以切换六组舞台动作，完整图库支持按动作搜索。

| 风格 | 动图示例 | 在线展台 |
| --- | --- | --- |
| 圆润 Q 版 | ![Q 版一里受惊](docs/previews/hitori-startled.gif) ![Q 版虹夏演奏](docs/previews/nijika-working.gif) ![Q 版凉思考](docs/previews/ryo-thinking.gif) ![Q 版喜多欢呼](docs/previews/ikuyo-cheer.gif) | [圆润 Q 版](https://lofisu.github.io/lofibot-design/) |
| 像素版 | ![像素一里受惊](docs/previews/pixel/hitori-startled.gif) ![像素虹夏演奏](docs/previews/pixel/nijika-working.gif) ![像素凉思考](docs/previews/pixel/ryo-thinking.gif) ![像素喜多欢呼](docs/previews/pixel/ikuyo-cheer.gif) | [像素版](https://lofisu.github.io/lofibot-design/pixel/) |

[横幅展台](https://lofisu.github.io/lofibot-design/banners/)收录了 **20 张可下载的 PNG 示例**，包括复古街机、音乐工作室和城市夜景。

## 一套包，三个 Skill

| Skill | 能做什么 | 可以这样用 |
| --- | --- | --- |
| [`$anime-avatar-gifs`](skills/anime-avatar-gifs/SKILL.md) | 圆润 Q 版贴纸、聊天表情和 Bot 状态 GIF | “给我的三个原创角色做 Q 版贴纸，包含待机、问候、思考和任务完成。” |
| [`$pixel-avatar-gifs`](skills/pixel-avatar-gifs/SKILL.md) | 保持像素边缘的角色头像和循环动作 | “给我的像素乐队每个角色做十种表情和演奏动作。” |
| [`$brand-banner`](skills/brand-banner/SKILL.md) | README 头图、落地页主图和品牌横幅变体 | “用 Orbit Studio 的字标设计三张不同构图的 3:1 README 横幅。” |

两个 GIF Skill 共用[图集与动作清单](skills/anime-avatar-gifs/references/manifest.md)，可重复生成同样的帧序、节奏和循环。横幅 Skill 使用你提供的品牌名字、配色与素材。

## 安装到 Codex 项目

[插件清单](plugin.json)定义了整个 Skill 包。也可以把三个 Skill 一次性复制进项目的 `.agents/skills`：

```bash
git clone https://github.com/LofiSu/lofibot-design.git
mkdir -p /path/to/your/project/.agents/skills
cp -R lofibot-design/skills/. /path/to/your/project/.agents/skills/
```

## 本地重建示例

安装 Python 3.9+ 和 FFmpeg，然后从克隆下来的仓库目录运行：

```bash
python3 -m pip install -r skills/anime-avatar-gifs/requirements.txt
python3 skills/anime-avatar-gifs/scripts/build.py examples/bocchi-chibi/kit.json dist
python3 skills/anime-avatar-gifs/scripts/build.py examples/bocchi/kit.json dist/pixel
```

打开 `dist/index.html` 查看圆润 Q 版，或打开 `dist/pixel/index.html` 查看像素版。仓库内的图集可以离线重建 GIF。绘制新角色图集和横幅需要图像生成工具。

## 许可

Skill、构建器和网站模板采用 [MIT 许可](LICENSE)。已有角色与参考作品的权利归各自权利人。

如果这套工具帮你做出了喜欢的角色或品牌素材，欢迎给[仓库点个 Star](https://github.com/LofiSu/lofibot-design)。
