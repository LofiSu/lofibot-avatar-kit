# LofiBot Design

**角色就位，世界开场。**

[简体中文](README.zh-CN.md) · [English](README.md) · [在线展台](https://lofisu.github.io/lofibot-design/) · [在 GitHub 点 Star](https://github.com/LofiSu/lofibot-design)

[![LofiBot Design 夜间疾速横幅](examples/banners/assets/night-sprint.png)](https://lofisu.github.io/lofibot-design/banners/)

一套开源 Agent Skills，用来制作 **圆润 Q 版 GIF、像素头像 GIF 和品牌横幅**。可以把自己的角色做成聊天贴纸和 Bot 状态动图，也能用自己的字标和配色，做出一组风格统一的 README 头图。

## 作品展台

四位角色、两种画风、**800 张可下载的动图**。《孤独摇滚！》的同一组动作可以做成圆润贴纸，也可以做成像素头像。下面可以直接对比效果。

### 01 · 认识结束乐队

| 画风 | 后藤一里 | 伊地知虹夏 | 山田凉 | 喜多郁代 |
| --- | --- | --- | --- | --- |
| [圆润 Q 版](https://lofisu.github.io/lofibot-design/) | <img src="docs/previews/hitori-startled.gif" alt="圆润 Q 版 · 后藤一里" width="128"> | <img src="docs/previews/nijika-working.gif" alt="圆润 Q 版 · 伊地知虹夏" width="128"> | <img src="docs/previews/ryo-thinking.gif" alt="圆润 Q 版 · 山田凉" width="128"> | <img src="docs/previews/ikuyo-cheer.gif" alt="圆润 Q 版 · 喜多郁代" width="128"> |
| [像素版](https://lofisu.github.io/lofibot-design/pixel/) | <img src="docs/previews/pixel/hitori-startled.gif" alt="像素版 · 后藤一里" width="128"> | <img src="docs/previews/pixel/nijika-working.gif" alt="像素版 · 伊地知虹夏" width="128"> | <img src="docs/previews/pixel/ryo-thinking.gif" alt="像素版 · 山田凉" width="128"> | <img src="docs/previews/pixel/ikuyo-cheer.gif" alt="像素版 · 喜多郁代" width="128"> |

### 02 · 从排练室到安可

[打开互动舞台](https://lofisu.github.io/lofibot-design/)，让四位角色同步切换演出片段。

| 开场第一拍 | 合奏对拍 | 副歌高点 | 安可返场 |
| --- | --- | --- | --- |
| <img src="https://lofisu.github.io/lofibot-design/hitori-opening.gif" alt="开场第一拍" width="128"> | <img src="https://lofisu.github.io/lofibot-design/nijika-duet.gif" alt="合奏对拍" width="128"> | <img src="https://lofisu.github.io/lofibot-design/ryo-chorus.gif" alt="副歌高点" width="128"> | <img src="https://lofisu.github.io/lofibot-design/ikuyo-encore.gif" alt="安可返场" width="128"> |

### 03 · 给 Bot 的每个状态配一个表情

用同一个角色演示一轮任务流转。收到请求时打个招呼，执行时动起来，卡住时提示你，完成时庆祝一下。

| 收到任务 | 正在执行 | 卡住了 | 任务完成 |
| --- | --- | --- | --- |
| <img src="https://lofisu.github.io/lofibot-design/pixel/hitori-received.gif" alt="收到任务" width="128"> | <img src="https://lofisu.github.io/lofibot-design/pixel/hitori-working.gif" alt="正在执行" width="128"> | <img src="https://lofisu.github.io/lofibot-design/pixel/hitori-blocked.gif" alt="卡住了" width="128"> | <img src="https://lofisu.github.io/lofibot-design/pixel/hitori-done.gif" alt="任务完成" width="128"> |

### 04 · 同一个吉祥物，六种横幅风格

同一个 LofiBot 吉祥物可以出现在霓虹街头、复古街机或印刷风海报里。点击图片可打开原尺寸 PNG，或[浏览全部 20 张横幅](https://lofisu.github.io/lofibot-design/banners/)。

| 动作海报 | 像素街机 | 墨线漫画 |
| --- | --- | --- |
| [![动作海报](docs/previews/banners/night-sprint.jpg)](https://lofisu.github.io/lofibot-design/banners/night-sprint.png) | [![像素街机](docs/previews/banners/pixel-signal.jpg)](https://lofisu.github.io/lofibot-design/banners/pixel-signal.png) | [![墨线漫画](docs/previews/banners/ink-comic.jpg)](https://lofisu.github.io/lofibot-design/banners/ink-comic.png) |

| 霓虹城市 | 孔版印刷 | 宇宙流行 |
| --- | --- | --- |
| [![霓虹城市](docs/previews/banners/neon-rain.jpg)](https://lofisu.github.io/lofibot-design/banners/neon-rain.png) | [![孔版印刷](docs/previews/banners/risograph.jpg)](https://lofisu.github.io/lofibot-design/banners/risograph.png) | [![宇宙流行](docs/previews/banners/cosmic-headphones.jpg)](https://lofisu.github.io/lofibot-design/banners/cosmic-headphones.png) |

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

## 支持项目

如果你喜欢 LofiBot Design，欢迎[通过微信自愿赞赏支持 LofiSu](https://github.com/LofiSu/LofiSu/blob/main/Appreciate.md)。

<a href="https://github.com/LofiSu/LofiSu/blob/main/Appreciate.md"><img src="https://raw.githubusercontent.com/LofiSu/LofiSu/main/assets/wechat-appreciate.jpg" alt="支持 LofiSu 的微信自愿赞赏码" width="320"></a>
