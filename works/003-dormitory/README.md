# 003　十万人宿舍

[Blender 工程](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/003-dormitory/scene.blend) · [交换模型 GLB](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/works/003-dormitory/model.glb) · [建模脚本](source/model.py)

[下载模型展厅](https://raw.githubusercontent.com/BlackJack513/WorldForge/main/WorldForge.html)，双击后选择「十万人宿舍 → 在线查看」。

![地下一层的万人食堂](cover.png)

从中庭输入床号，找一找第 100,000 张床。北、西、南、东四区各有五排，每排分内外两面，每面 50 层，每层 50 铺。

底部「万人食堂」通往 B1。20 组餐区，每组 50 张十人桌。试着在日常的 3,706 位食客和 10,000 席满座之间切换。数字只描述模型规模，未模拟供餐速度或疏散。

## 怎么改

用 Blender 4.5 打开 scene.blend。2,000 个床位模组共享四种网格。只改单组时，先把网格变成单用户数据。更改床位布局还需要同步网页里的定位公式。餐桌与同编号的 B1_RUSH 对象应一起移动。

保存工程后，在仓库根目录运行 `npm run refresh -- 003` 和 `npm run check -- 003`。重建标牌时使用 Windows 微软雅黑粗体。工程中的标识已经转成几何体，仓库不含字体文件。

代码和原创模型沿用 [MIT 许可](../../LICENSE)。
