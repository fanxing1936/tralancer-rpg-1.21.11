# BOSS 生成建筑原件来源清单

原件（`.zip` 世界存档、`.schem` 等）不进仓库，仅本地保存在 `_tools/bossgen_ref/raw/`；运行 `python _tools/bossgen_build.py` 转换后的 `.nbt` 与 `meta.json` 存放在 `_tools/bossgen_ref/struct/` 并由 `add_bossgen.py` 拷入数据包。

| 结构键 | 用途 | 对应 BOSS | 原件来源（2026-12-03 用户交付） | 转换说明 |
|---|---|---|---|---|
| `cathedral` | 圣城大教堂 | 教皇、篡夺者 | PlanetMinecraft *Long White Gothic Church*（Google Drive 存档 `Новый мир (6)`） | 裁切主建筑 `111×212×162`，`chain` → `iron_chain`，室内空气清至 `y≤36`，按实际轮廓生成 32 格深闪长岩地基裙边 |
| `throne` | 七罪王座（通用） | 七宗罪领主（7 柱） | `minecraft-sword-in-the-stone.zip`（存档 `Minecraft Sword in the Stone`） | 去掉 `y≤-61` 平地底板，保留 `117×149×117` 巨岩与石中剑雕塑，祭坛坪置于雕塑正前方脚下，32 格深石头裙边 |
| `lone_fort_outpost` | 圣殿前哨（独立新增，保留原孤堡） | 圣殿大团长雅克 | `coignawen-castle.schem` | `75×76×75`，`grass` → `short_grass`，去屏障方块，按用户「自然衔接」要求将 `y≤25` 占位羊毛/陶瓦山丘转为草方块/泥土/粗泥/自然岩壁，32 格深石头裙边 |
