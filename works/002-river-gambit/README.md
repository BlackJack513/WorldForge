# 002　楚河金错

[看解说短片](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/002-river-gambit/showcase.mp4)　·　[下载字幕](showcase.srt)　·　[离线交互预览](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/002-river-gambit/offline.zip)　·　[建模工程](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/002-river-gambit/scene.blend)　·　[交换模型](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/002-river-gambit/model.glb)

红方朝南，黑方朝北。每一枚都把棋字留在中央。把七种棋子放在一起，细看外圈的纹饰，就能读出各自的走法和性格。

| 纹饰 | 红黑对照 |
| --- | --- |
| **帅与将 · 双龙拱珠**　两条龙向内收爪，沿棋腰铺开祥云。 | ![帅将](film/stills/04.jpg) |
| **仕与士 · 九宫禁卫**　从屋檐往下看，城门一直延伸到棋子侧面。 | ![仕士](film/stills/07.jpg) |
| **相与象 · 江山如画**　两枚靠拢，青绿山水之间接起一条江。 | ![相象](film/stills/10.jpg) |
| **马 · 飞马过关**　马跃过山关，追逐前方的飞燕。 | ![马](film/stills/13.jpg) |
| **车 · 铁骑破阵**　轮辐、战旗与层叠的甲片围着棋字。 | ![车](film/stills/15.jpg) |
| **炮 · 重炮镇关**　厚壁炮口略向外转，垂下的锁链穿过关楼。 | ![炮](film/stills/18.jpg) |
| **兵与卒 · 百战不退**　十枚棋子各有行军队列，每枚侧壁上都有二十名甲士。 | ![兵卒](film/stills/21.jpg) |

![楚河汉界 · 江上归舟](gallery/river.jpg)

棋盘只在外框嵌细线，角落做短回纹。远山下的一叶乌篷，要靠近才能看到。

## 制作说明

- [建模脚本](source/model.py)使用 Blender Python 与程序化网格。完整工程保留可编辑集合、材质和镜头。成对棋子的两翼共享网格，想改单枚造型可先让网格独立。仅作数字展示，未做实物开模验证。
- [剪辑工程](edit.blend)请随同本目录下的 `film/stills` 与 `renders/edit` 一起下载。它使用各阶段 Blender 实际渲染的画面，通过视频序列编辑器的关键帧、叠化和切换展示纹饰。全盘开场和结尾使用最终棋盘，局部对照镜头来自各兵种定稿机位。
- 在仓库根目录运行 `npm run film -- 002` 可用随附的图像、字卡和音轨生成成片。若只想改剪辑，请先另存工程，以免脚本重建时间线。早期对照稿、试渲和本地备份未公开，旧稿对照脚本需对应备份。
- 中文解说稿见 [narration.json](source/narration.json)，最后一列用于多音字校读。微软云希合成普通话旁白，无背景音乐。字体采用华文新魏、华文行楷、华文楷体、微软雅黑与 Georgia，未分发字体文件。重新生成字形和字幕需要本机安装对应字体。字体及语音服务按各自条款使用。
- 若需重新配音，另行安装 Python 3.12、edge-tts、imageio-ffmpeg、NumPy 和 Pillow，依次运行 `source/narrate.py`、`source/soundtrack.py`、`source/plates.py`，再从仓库根目录出片。第一步会把解说文稿交给微软合成。
- 离线预览在全盘转动时用模型俯视贴图简化微雕，停止或放大后恢复。Three.js 的 MIT 许可保留在网页中。
