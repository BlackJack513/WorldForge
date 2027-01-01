# 004　两个人的家

[全屋工程](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/004-our-courtyard/scene.blend) · [静态 GLB](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/004-our-courtyard/model.glb) · [动画 GLB](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/004-our-courtyard/animated.glb) · [平面图](plan.png) · [影片工程](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/004-our-courtyard/tour.blend)

## 按需看房

1. [保存 WorldForge.html](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/004-our-courtyard/WorldForge.html) 后双击打开。如果浏览器显示源码，用 Ctrl+S 保存为 .html。也可以在[文件页](WorldForge.html)点 Download raw file。
2. 点「在线查看」。入口按需从 GitHub 载入住宅（约 79 MB）或角色（约 53 MB），在浏览器内校验文件后展示。适合支持 WebGL 2 的桌面 Chrome 和 Edge。只浏览时不需要 Git、Blender 或完整仓库。
3. 返回展厅会卸载当前画面，浏览器可能保留临时数据。只有主动点「存为离线版」或「工程」才会保存大文件。离线版内含模型和交互，可直接双击。入口使用发布时的固定版本，更新时请重新下载入口。

建模源码在 source，别墅互动源码在 viewer。

![朝向泳池的客厅、电竞房和主卧](cover.png)

两个人一起住，哪里适合并排坐下，哪里又该给彼此留点空间？这座单层住宅从北门进，经过厨房和开敞客厅，一直走到池畔露台。西边是书房、温室与双人电竞房，东边是卧室和汤浴间。

## 顺着家务走一圈

| 北门旁的客卫 | 主卧外的床品车 |
| --- | --- |
| ![圆镜和高窗](gallery/bath.jpg) | ![从双格柜拉出的换洗小车](gallery/linen.jpg) |
| 进门后推开木门，先看见洗手台。来客不用经过卧室。 | 「青松」和「琥珀」两套床品分开放，小车从柜底拉出 1.25 米。 |

![东晒院](gallery/court.png)

互动版在「玄关 → 两人回家」可以开门和取车。切到「家务 → 晨光晒院」，把晾杆降下来，试试「晒两床被」。这里的日照、排水和设备是概念演示。

## 编辑与研究

- 用 Blender 4.5 打开 `scene.blend` 修改第 32 版全屋。使用第 1、140、300 帧对照机关状态。静态 GLB 用于网页，动画 GLB 另含 10 段独立动作。
- `tour.blend` 是 75 镜的拍摄时间线。客卫在第 451 帧，床品柜在第 8581 帧，小车在第 8701 帧。参见[分镜](tour.json)。影片后期着色、混音和渲染中间文件不在本仓库。
- [基础建模](source/model.py)是早期房屋生成代码，输出独立的 base-study.blend。后续在保存的工程上逐版修改。[晒院](source/v31/court.md)、[客卫](source/v32/upgrade.md)和[小车](source/v32/linen.py)保留了设计参数。编辑当前版本请从现成工程开始。
- 在仓库根目录运行 `npm ci`。修改后用 Blender 的后台模式载入 scene.blend 并执行仓库的 tools/export.py，再运行 `node works/004-our-courtyard/viewer/pack.mjs` 生成独立网页。要同步动画 GLB，另用 Python 执行 `python works/004-our-courtyard/source/animated_glb.py`。平面图脚本需 Pillow 和本机字体。

## 知秋 · 流霜

[角色工程](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/004-our-courtyard/character/scene.blend) · [带骨骼的 GLB](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/004-our-courtyard/character/model.glb) · [建模源码](source/v27/build.py)

![知秋三维模型渲染](character/cover.png)

独立角色工程使用 69 根骨骼，保留起身、走路和抱起浴巾的动作。全屋互动采用较早的角色版本，影片采用第 27 版。角色造型参考 ZipZipPipe 版 GPT 娘和白发龙娘设定，经项目作者确认可公开改编造型。图中和互动卡片上展示的是模型渲染。仓库不分发参考原图，也不授予对原画或角色设定的额外权利。

代码和原创建筑、家具模型沿用仓库 [MIT 许可](../../LICENSE)。交互页使用 Three.js 和本项目的 Sound 录音，保留原有署名。文字几何与图表用系统字体制作，未分发字体文件。

