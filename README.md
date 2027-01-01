# WorldForge

四件可以走近、旋转和拆开研究的三维作品。从北屿灯塔的栈桥走到棋盘边，再到容纳十万张床的宿舍，最后回到两个人的家。

**[下载轻量模型展厅 · 约 235 KB](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/WorldForge.html)**　·　[文件页](WorldForge.html)　·　[使用说明](#按需查看)

在 GitHub 上直接点作品图片就能浏览图集。想动手开门、拉出床品车或输入床号找位置，下载上面的展厅，双击后选择「在线查看」。每次只加载你选中的作品。

## 004　两个人的家 · A Home for Two

[下载轻量看房入口 · 约 75 KB](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/004-our-courtyard/WorldForge.html)　·　[使用方式](works/004-our-courtyard/#按需看房)

[参观与建模说明](works/004-our-courtyard/) · [全屋平面图](works/004-our-courtyard/plan.png) · [Blender 工程](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/004-our-courtyard/scene.blend) · [动画 GLB](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/004-our-courtyard/animated.glb) · [知秋](works/004-our-courtyard/character/)

[![两个人的家 · 池畔](works/004-our-courtyard/cover.png)](works/004-our-courtyard/)

第 32 版保留了并排开黑的电竞房和池畔露台，也给日常小事留足空间。进门就能洗手，换下的床单可以放进柜底的小车，两床被子在同一层就能晒。

## 003　十万人宿舍 · Dormitory

[走进中庭](works/003-dormitory/) · [Blender 工程](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/003-dormitory/scene.blend) · [GLB](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/003-dormitory/model.glb)

[![十万人宿舍 · 地下一层](works/003-dormitory/cover.png)](works/003-dormitory/)

十万张床怎样编号？一千张十人桌放在一起有多大？试着找一找自己的床位，再乘直梯到地下一层，切换日常和满座两种状态。

## 002　楚河金错 · River Gambit

[观看三维运镜版 MP4（云希解说）](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/002-river-gambit/showcase.mp4)　·　[下载离线预览 ZIP](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/002-river-gambit/offline.zip)　·　[七种棋子图鉴](works/002-river-gambit/)　·　[Blender 运镜工程](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/002-river-gambit/orbit.blend)　·　[开局工程](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/002-river-gambit/scene.blend)　·　[GLB](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/002-river-gambit/model.glb)

[![楚河金错 · 标准开局](works/002-river-gambit/gallery/board.jpg)](works/002-river-gambit/)

隔着棋盘，先认出字。拿近了，才看见龙爪向内收拢，宫门从棋面垂到侧壁，一枚小兵的棋腰上走着二十名甲士。

## 001　北屿灯塔 · North Shoal

[观看环绕 MP4](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/001-beacon/showcase.mp4)　·　[离线预览文件](works/001-beacon/index.html)　·　[Blender 工程](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/001-beacon/scene.blend)　·　[GLB](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/001-beacon/model.glb)

[![北屿灯塔 · 岛屿全景](works/001-beacon/cover.png)](works/001-beacon/)

沿栈桥登上低多边形海岛，经过守塔人的小屋，绕到悬崖背面看灯室。此片保留无声环绕。

## 按需查看

- **浏览**　展厅只保存缩略图和载入逻辑。用近期的 Chrome 或 Edge 联网打开，支持 WebGL 2。浏览器如显示源码，在[文件页](WorldForge.html)点 Download raw file。重开时会重新加载所选模型，浏览器可能留下临时文件。
- **流量**　首次查看灯塔约 2 MB，象棋约 97 MB，宿舍约 74 MB，住宅约 79 MB，独立角色约 53 MB。展厅按固定版本和 SHA-256 核验数据。更新时请重新下载展厅。
- **离线**　选「存为离线版」可单独保存一件完整互动作品。选「工程」下载对应的 Blender 源文件。左键旋转，滚轮缩放，右键平移。住宅和宿舍建议用桌面设备。大型工程不必整仓克隆。
- **视频**　001 和 002 继续保留原有 MP4，002 另附 [SRT 字幕](works/002-river-gambit/showcase.srt)。003、004 主要提供模型和交互源码。004 附 75 镜拍摄工程与分镜。

### 只取一件作品

只想看模型时，使用上面的展厅即可。如果要在 Git 中修改某一件作品，可以先用稀疏检出取回指定目录。以下命令只取 004 及其预览工具，替换最后一个目录就能换作品。不要在稀疏检出时重新生成全仓目录。

```sh
git clone --depth=1 --filter=blob:none --sparse https://github.com/BlackJack513/WorldForge.git
cd WorldForge
git sparse-checkout set tools viewer works/004-our-courtyard
```

这会在本机保存所选文件和部分 Git 对象。当前发布只覆盖作品页列出的文件。本地原图、创作历史、剪辑素材和缓存未包含在 003、004 的公开版本内。

## 本地维护

安装 Node.js 20.11+，在根目录运行 `npm ci`。设置 `BLENDER` 指向 Blender 4.5、`CHROME` 指向 Chrome 或 Edge。修改前请另存工程，保留命名和层级。

- `npm run preview -- 004` 从已有 GLB 生成离线网页。
- `npm run refresh -- 004` 从保存的 scene.blend 导出 GLB 并重新打包网页。
- `npm run check -- 004` 检查机位和离线交互。换成 003 可复核十万张床和万人食堂。
- 只需编辑当前模型时直接使用对应的 scene.blend。004 的基础脚本保留早期设计，不能从零重建第 32 版的全部改动。

代码许可见 [LICENSE](LICENSE)。[象棋制作说明](works/002-river-gambit/README.md#制作说明)与[知秋角色说明](works/004-our-courtyard/README.md)列明素材来源和使用范围。
