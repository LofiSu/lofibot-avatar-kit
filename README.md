# LofiBot Design

LofiBot 的开源设计 Skill 包。安装一包即可使用三个独立的 Skill。

| Skill | 用途 | 在线示例 |
| --- | --- | --- |
| [`$anime-avatar-gifs`](skills/anime-avatar-gifs/) | 圆润 Q 版贴纸、聊天反应和 Bot 状态 GIF | [圆润 Q 版展台](https://lofisu.github.io/lofibot-design/) |
| [`$pixel-avatar-gifs`](skills/pixel-avatar-gifs/) | 像素头像、角色动作和演奏 GIF | [像素版展台](https://lofisu.github.io/lofibot-design/pixel/) |
| [`$brand-banner`](skills/brand-banner/) | 任意品牌的横幅、README 头图和风格变体 | [横幅展台](https://lofisu.github.io/lofibot-design/banners/) |

## LofiBot 横幅示例

[原版横幅](https://github.com/LofiSu/LofiBot/blob/main/docs/assets/lofibot-banner.png)是品牌参考。素材库共有 **20 张**，覆盖城市光影、音乐日常、平面编辑、动作海报和复古像素。以下是三张示例。[查看全部横幅](https://lofisu.github.io/lofibot-design/banners/)

| 夜间疾速 | 音乐工作室 | 像素信号 |
| --- | --- | --- |
| ![夜间疾速](examples/banners/assets/night-sprint.png) | ![音乐工作室](examples/banners/assets/lofi-studio.png) | ![像素信号](examples/banners/assets/pixel-signal.png) |

## 两套《孤独摇滚！》示例

每套都有 4 位角色、100 种动作，共 400 个 GIF。在线展台支持互相切换、搜索动作、并排预览和单张下载。

### 圆润 Q 版贴纸

圆脸、单色线稿和白边贴纸轮廓。[在线演示](https://lofisu.github.io/lofibot-design/) · [图集与配置](examples/bocchi-chibi/)

| 后藤一里 · 吓一跳 | 伊地知虹夏 · 演奏 | 山田凉 · 思考 | 喜多郁代 · 欢呼 |
| --- | --- | --- | --- |
| ![Q 版一里受惊](docs/previews/hitori-startled.gif) | ![Q 版虹夏演奏](docs/previews/nijika-working.gif) | ![Q 版凉思考](docs/previews/ryo-thinking.gif) | ![Q 版喜多欢呼](docs/previews/ikuyo-cheer.gif) |

### 像素版

块状像素、有限色板和清晰的游戏头像轮廓。[在线演示](https://lofisu.github.io/lofibot-design/pixel/) · [图集与配置](examples/bocchi/)

| 后藤一里 · 吓一跳 | 伊地知虹夏 · 演奏 | 山田凉 · 思考 | 喜多郁代 · 欢呼 |
| --- | --- | --- | --- |
| ![像素一里受惊](docs/previews/pixel/hitori-startled.gif) | ![像素虹夏演奏](docs/previews/pixel/nijika-working.gif) | ![像素凉思考](docs/previews/pixel/ryo-thinking.gif) | ![像素喜多欢呼](docs/previews/pixel/ikuyo-cheer.gif) |

## 安装整包

仓库根目录的 [`plugin.json`](plugin.json) 把三个 Skill 声明为同一个可移植 Agent Plugins 包。也可以把 `skills/` 里的三个目录一次性复制到 Codex 项目的 skills 目录：

```bash
git clone https://github.com/LofiSu/lofibot-design.git
mkdir -p /path/to/your/project/.agents/skills
cp -R lofibot-design/skills/. /path/to/your/project/.agents/skills/
```

- `$anime-avatar-gifs` 给三个角色做圆润贴纸，包含待机、问候、思考和任务完成。
- `$pixel-avatar-gifs` 做一套保持像素边缘的乐队头像，每个角色 10 种动作。
- `$brand-banner` 用品牌「Orbit Studio」和附件中的字标，做三张不同构图的 3:1 README 横幅。

两个头像 Skill 共用[图集与动作清单格式](skills/anime-avatar-gifs/references/manifest.md)和离线构建器。横幅与新角色图集的绘制需要图像生成工具。

## 本地重建示例

需要 Python 3.9+ 和 FFmpeg。从克隆的仓库目录运行：

```bash
python3 -m pip install -r skills/anime-avatar-gifs/requirements.txt
# 圆润 Q 版
python3 skills/anime-avatar-gifs/scripts/build.py examples/bocchi-chibi/kit.json dist

# 像素版
python3 skills/anime-avatar-gifs/scripts/build.py examples/bocchi/kit.json dist/pixel
```

打开 `dist/index.html` 进入 Q 版，或打开 `dist/pixel/index.html` 进入像素版。两套都构建后可从展台导航直接切换。

## 素材与许可

本示例是滨路晶《孤独摇滚！》的同人展示。贴纸配色和比例参考 [Pixiv 四色乐队插画](https://www.pixiv.net/artworks/119328695)，反应节奏参考 [B 站表情 GIF 合集](https://www.bilibili.com/opus/726412551997358104)。仓库内的生成图集与配置可以离线重建。

Skill、构建器和网站模板使用 [MIT 许可](LICENSE)。原作角色和参考作品的权利归各自权利人。
