# LofiBot Avatar Kit

把动漫角色画成可复用的关键帧，再批量导出头像、聊天表情和 Bot 状态 GIF。仓库包含可安装的 Agent Skill、离线构建器和可部署的动作展台。

## 两套《孤独摇滚！》示例

每套都有 4 位角色、100 种动作，共 400 个 GIF。在线展台支持互相切换、搜索动作、并排预览和单张下载。

### 圆润 Q 版贴纸

圆脸、单色线稿和白边贴纸轮廓。[在线演示](https://lofisu.github.io/lofibot-avatar-kit/) · [图集与配置](examples/bocchi-chibi/)

| 后藤一里 · 吓一跳 | 伊地知虹夏 · 演奏 | 山田凉 · 思考 | 喜多郁代 · 欢呼 |
| --- | --- | --- | --- |
| ![Q 版一里受惊](docs/previews/hitori-startled.gif) | ![Q 版虹夏演奏](docs/previews/nijika-working.gif) | ![Q 版凉思考](docs/previews/ryo-thinking.gif) | ![Q 版喜多欢呼](docs/previews/ikuyo-cheer.gif) |

### 像素版

块状像素、有限色板和清晰的游戏头像轮廓。[在线演示](https://lofisu.github.io/lofibot-avatar-kit/pixel/) · [图集与配置](examples/bocchi/)

| 后藤一里 · 吓一跳 | 伊地知虹夏 · 演奏 | 山田凉 · 思考 | 喜多郁代 · 欢呼 |
| --- | --- | --- | --- |
| ![像素一里受惊](docs/previews/pixel/hitori-startled.gif) | ![像素虹夏演奏](docs/previews/pixel/nijika-working.gif) | ![像素凉思考](docs/previews/pixel/ryo-thinking.gif) | ![像素喜多欢呼](docs/previews/pixel/ikuyo-cheer.gif) |

## 安装 Skill

从仓库复制 [`anime-avatar-gifs/`](anime-avatar-gifs/) 到 Agent 的 skills 目录。Codex 的项目内安装示例：

```bash
git clone https://github.com/LofiSu/lofibot-avatar-kit.git
mkdir -p /path/to/your/project/.agents/skills
cp -R lofibot-avatar-kit/anime-avatar-gifs /path/to/your/project/.agents/skills/
```

调用 **`$anime-avatar-gifs`**，给它角色参考、风格和动作清单。例如：

> 给这三个角色做一套圆润贴纸头像。每人 10 种 GIF，包含待机、打招呼、思考和任务完成。做一个可以切换动作的预览页。

Skill 会规划角色列、关键帧行、动作节奏和输出清单。更换图集和 [JSON 配置](anime-avatar-gifs/references/manifest.md) 即可制作不同角色、人数和画风的套装。

## 本地重建示例

需要 Python 3.9+ 和 FFmpeg。从克隆的仓库目录运行：

```bash
python3 -m pip install -r anime-avatar-gifs/requirements.txt
# 圆润 Q 版
python3 anime-avatar-gifs/scripts/build.py examples/bocchi-chibi/kit.json dist

# 像素版
python3 anime-avatar-gifs/scripts/build.py examples/bocchi/kit.json dist/pixel
```

打开 `dist/index.html` 进入 Q 版，或打开 `dist/pixel/index.html` 进入像素版。两套都构建后可从展台导航直接切换。

## 素材与许可

本示例是滨路晶《孤独摇滚！》的同人展示。贴纸配色和比例参考 [Pixiv 四色乐队插画](https://www.pixiv.net/artworks/119328695)，反应节奏参考 [B 站表情 GIF 合集](https://www.bilibili.com/opus/726412551997358104)。仓库内的生成图集与配置可以离线重建。

Skill、构建器和网站模板使用 [MIT 许可](LICENSE)。原作角色和参考作品的权利归各自权利人。
