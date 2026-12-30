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

## 三维运镜版

![同一段运镜的三个时刻，镜头从仕字降至宫门](gallery/guard.png)

从棋面的金字降到棋腰，沿着门狮、云纹和甲士绕拍。22 段镜头使用同一套三维模型。双子对照和单子赏纹采用临时摆位，首尾展示标准开局。全片 1 分 57 秒，1080p，30 帧，云希旁白与中文字幕。

[下载 Blender 运镜工程](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/002-river-gambit/orbit.blend) · [镜头轨迹](source/orbit_path.py) · [上一版静帧剪辑存档](https://github.com/BlackJack513/WorldForge/tree/77bb434a75f20c86402724b9cd238900f2b60474/works/002-river-gambit)

工程中的相机 60 逐帧记录机位和焦距，拖动时间线可看摆位和视角。成片由 ModernGL 逐帧投影 GLB 网格，再加入标题、字幕与配音。Blender 预演采用原工程灯光，外观与成片略有差异。仓库 MP4 经过码率压缩，保留完整时长和分辨率。

## 制作说明

- [建模脚本](source/model.py)使用 Blender Python 与程序化网格。完整工程保留可编辑集合、材质和镜头。成对棋子的两翼共享网格，想改单枚造型可先让网格独立。仅作数字展示，未做实物开模验证。
- 使用 Python 3.12，安装 moderngl==5.12.0、glcontext==3.0.0、imageio-ffmpeg、NumPy 和 Pillow。设置 WORLDFORGE_PYTHON 指向 Python，可在 Windows 下使用支持 OpenGL 3.3 和四倍多重采样的设备运行 `npm run film -- 002`。配音和字幕素材位于 `renders/edit`。如修改了 [镜头轨迹](source/orbit_path.py)，可从作品目录执行 `blender -b scene.blend -P source/orbit_scene.py` 重建运镜工程。请先另存手动修改过的文件。
- [旧版剪辑工程](edit.blend)使用 `film/stills` 与 `renders/edit` 下的素材。历史试稿与本地备份不在仓库内。
- 中文解说稿见 [narration.json](source/narration.json)，最后一列用于多音字校读。微软云希合成普通话旁白，无背景音乐。字体采用华文新魏、华文行楷、华文楷体、微软雅黑与 Georgia，未分发字体文件。重新生成字形和字幕需要本机安装对应字体。字体及语音服务按各自条款使用。
- 若需重新配音，另行安装 Python 3.12、edge-tts、imageio-ffmpeg、NumPy 和 Pillow，依次运行 `source/narrate.py`、`source/soundtrack.py`、`source/plates.py`，再从仓库根目录出片。第一步会把解说文稿交给微软合成。
- 离线预览在全盘转动时用模型俯视贴图简化微雕，停止或放大后恢复。Three.js 的 MIT 许可保留在网页中。
