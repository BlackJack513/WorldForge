# WorldForge

从一座海岛灯塔、一盘中国象棋，到一栋为两个人设计的家。点击图片进入作品页，按需查看与下载。

## 004　两个人的家 · A Home for Two

[下载轻量看房入口 · 约 75 KB](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/004-our-courtyard/WorldForge.html)　·　[使用方式](works/004-our-courtyard/#按需看房)

[参观与建模说明](works/004-our-courtyard/) · [全屋平面图](works/004-our-courtyard/plan.png) · [Blender 工程](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/004-our-courtyard/scene.blend) · [动画 GLB](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/004-our-courtyard/animated.glb) · [知秋](works/004-our-courtyard/character/)

[![两个人的家 · 池畔](works/004-our-courtyard/cover.png)](works/004-our-courtyard/)

第 32 版保留了并排开黑的电竞房和池畔露台，也给日常小事留足空间。进门就能洗手，换下的床单可以放进柜底的小车，两床被子在同一层就能晒。

## 002　楚河金错 · River Gambit

[观看三维运镜版 MP4（云希解说）](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/002-river-gambit/showcase.mp4)　·　[下载离线预览 ZIP](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/002-river-gambit/offline.zip)　·　[七种棋子图鉴](works/002-river-gambit/)　·　[Blender 运镜工程](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/002-river-gambit/orbit.blend)　·　[开局工程](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/002-river-gambit/scene.blend)　·　[GLB](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/002-river-gambit/model.glb)

[![楚河金错 · 标准开局](works/002-river-gambit/gallery/board.jpg)](works/002-river-gambit/)

隔着棋盘，先认出字。拿近了，才看见龙爪向内收拢，宫门从棋面垂到侧壁，一枚小兵的棋腰上走着二十名甲士。

## 001　北屿灯塔 · North Shoal

[观看环绕 MP4](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/001-beacon/showcase.mp4)　·　[离线预览文件](works/001-beacon/index.html)　·　[Blender 工程](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/001-beacon/scene.blend)　·　[GLB](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/001-beacon/model.glb)

[![北屿灯塔 · 岛屿全景](works/001-beacon/cover.png)](works/001-beacon/)

沿栈桥登上低多边形海岛，经过守塔人的小屋，绕到悬崖背面看灯室。此片保留无声环绕。

## 怎么看

- 点 MP4 链接播放或下载。002 带普通话旁白与中文字幕，另有 [SRT 字幕](works/002-river-gambit/showcase.srt)。
- 002 解压 `offline.zip`，001 在文件页用 **Download raw file** 下载 HTML。双击 `index.html` 后可断网使用。支持 WebGL 2 的浏览器里，左键旋转，滚轮缩放，右键平移，空格环绕，H 隐藏界面。
- 想自己摆一盘，用 Blender 4.5 打开 `scene.blend`，移动单枚棋子的父级空物体。全盘模型面数较多，低配置设备建议先看短片。
- 如只看一件作品，直接用上方链接下载所需文件即可。

## 本地维护

用 Node.js 运行 `npm ci`。设置环境变量 `BLENDER` 指向 Blender 4.5 可执行文件，`CHROME` 指向 Chrome 或 Edge。运行 `npm run refresh -- 002` 从保存的工程导出 GLB 和独立网页，`npm run check -- 002` 检查摆位与离线交互。编号换成 001 可更新灯塔。请先备份手工修改的文件。

代码许可见 [LICENSE](LICENSE)。字体、合成语音与第三方组件见[作品说明](works/002-river-gambit/README.md#制作说明)。
