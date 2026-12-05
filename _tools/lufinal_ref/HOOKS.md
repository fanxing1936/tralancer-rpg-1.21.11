# 路西法终战 · 前端挂钩清单

由 `_tools/add_lufinal_hooks.py` 生成，别手改。交接说明见 Claude Docs《路西法终战 · Antigravity 逻辑交接》。

- 带参数的用宏调用：`function rpg:lufinal/fx/rift/open {id:1,x:2450,z:1700}`。坐标都是方块整数，y 一律取坑底（storage rpg:abyss center.y）。
- 「执行者」写 BOSS / 玩家 / 某种生物的，要 `execute as <它> at @s run function …`；写「任意」的不挑执行者。
- 过场中 `#cut rpg_lufinal` = 1..4（A..D），否则 0；战斗逻辑在非 0 时整体暂停。
- 函数标签 `#rpg:lufinal/cut_end`（storage `rpg:lufinal last_cut`）与 `#rpg:lufinal/michael_hit`（storage `rpg:lufinal michael`）由前端调用，逻辑往 values 追加自己的函数。
- 联调：`tag @s add rpg.luf.debug` 后每个挂钩被调用时会在聊天栏打一行。

| 函数 | 宏参数 | 执行者 | 说明 |
| --- | --- | --- | --- |
| `rpg:lufinal/cut/play` | id | 任意 | 播过场 A/B/C/D；进场时 #cut rpg_lufinal = 1..4，结束时调 #rpg:lufinal/cut_end（storage rpg:lufinal last_cut） |
| `rpg:lufinal/vo/say` | id | 任意 | 播一句战斗台词 L02–L09、L14–L17、L20–L22：每场只播一次音，重复只出字幕，撞车排队 |
| `rpg:lufinal/vo/reset` | — | 任意 | 清空「已播过」记录（过场 A 开始时前端自己会调） |
| `rpg:lufinal/bar/stage` | n | 任意 | 血条横幅换成第 n 阶段的图案（1–4） |
| `rpg:lufinal/say/u05` | — | 玩家 | 献祭后：30 秒内跳坑免摔伤（动作栏） |
| `rpg:lufinal/say/u06` | — | 玩家 | 在无底坑以外献祭：余烬只在无底坑共鸣 |
| `rpg:lufinal/say/u07` | lord,move | 玩家 | 七罪借权播报：lord = 柱号 2–7，move = 招式中文名 |
| `rpg:lufinal/say/u08` | lord | 玩家 | 罪果成熟播报 |
| `rpg:lufinal/say/u09` | — | 玩家 | 金苹果落下播报 |
| `rpg:lufinal/say/u10` | — | 玩家 | 真实与虚妄提示：只有真身有影子 |
| `rpg:lufinal/say/u11` | — | 玩家 | 撒旦消化破绽：4 秒伤害翻倍 |
| `rpg:lufinal/say/u12` | n | 玩家 | 虚空池扩大到 n 格 |
| `rpg:lufinal/say/u13` | — | 玩家 | 逆圣化：魔化翻成圣光（同时调 fx/sanctify） |
| `rpg:lufinal/say/u15` | players | 任意 | 首杀全服播报，players = 参战玩家名字串 |
| `rpg:lufinal/pillars/warn` | lord | 任意 | 借权前 0.8 秒：点亮第 lord 柱、罪印、光链连到路西法（之后 16 刻再放招） |
| `rpg:lufinal/pillars/duet` | a,b | 任意 | 三阶段七罪合奏：两柱光链 + 合奏印 |
| `rpg:lufinal/pillars/relight` | lord | 任意 | 四阶段七罪归一：第 lord 柱复燃（1 = 傲慢，最后一步） |
| `rpg:lufinal/pillars/clear` | — | 任意 | 失败或重置：清掉七柱环全部显示 |
| `rpg:lufinal/fruit/grow` | — | 任意 | 二阶段：树冠结出 6 颗青涩罪果（tag rpg.luf.fruit，rpg_luf_lord = 柱号） |
| `rpg:lufinal/fruit/ripen` | lord | 任意 | 第 lord 颗罪果成熟：变成领主色 + 光晕 |
| `rpg:lufinal/fruit/burst` | lord | 任意 | 第 lord 颗罪果被打掉 |
| `rpg:lufinal/fruit/drop` | lord,x,z | 任意 | 第 lord 颗罪果落到 (x,z)：落点提前出预警圈由逻辑另调 fx/warn_circle |
| `rpg:lufinal/fruit/clear` | — | 任意 | 清掉全部罪果 |
| `rpg:lufinal/apple/land` | x,z | 任意 | 三阶段金苹果落在 (x,z)：一圈紫色光晕 |
| `rpg:lufinal/apple/pickup` | — | 玩家 | 捡起金苹果：屏幕边缘一闪紫 |
| `rpg:lufinal/apple/rot` | x,z | 任意 | 20 秒没人捡：化成一滩虚空斑 |
| `rpg:lufinal/fx/warn_circle` | x,z,r,t | 任意 | 地面预警圈：半径 r、持续 t 刻，颜色按当前阶段 |
| `rpg:lufinal/fx/throne/rise` | — | BOSS | 傲慢者的僭越：王座剪影升起 |
| `rpg:lufinal/fx/throne/break` | — | BOSS | 王座碎成金色碎片 |
| `rpg:lufinal/fx/quill/fire` | x,y,z | 毒刺藤 | 毒刺藤朝 (x,y,z) 射一根毒刺 |
| `rpg:lufinal/fx/quill/hit` | x,y,z | 任意 | 毒刺命中：绿色毒雾 |
| `rpg:lufinal/fx/seed/throw` | x,z | BOSS | 腐化种子撒向 (x,z) |
| `rpg:lufinal/fx/seed/burst` | x,z | 任意 | 种子炸开：毒雾贴花 + 序列帧 |
| `rpg:lufinal/fx/whisperer/blink` | — | 低语者 | 低语者瞬移：一圈叶片 |
| `rpg:lufinal/fx/leaper/slam` | x,z | 任意 | 跃叶砸地：泥土冲击环 + 叶片飞溅 |
| `rpg:lufinal/fx/crawl_trail` | — | BOSS | 爬行留下侵染痕（每 10 刻调一次） |
| `rpg:lufinal/fx/pounce/warn` | x,z | 任意 | 扑击预警 |
| `rpg:lufinal/fx/pounce/hit` | x,z | 任意 | 扑击命中：紫色抓痕 |
| `rpg:lufinal/fx/rift/open` | id,x,z | 任意 | 在 (x,z) 打开第 id 道虚空裂隙 |
| `rpg:lufinal/fx/rift/close` | id | 任意 | 第 id 道裂隙向内塌缩 |
| `rpg:lufinal/fx/blink/out` | — | BOSS | 闪现钻入：紫色碎片 |
| `rpg:lufinal/fx/blink/in` | x,z | 任意 | 闪现爬出：紫色碎片 |
| `rpg:lufinal/fx/corrupt/start` | r | BOSS | 侵染蔓延：6 秒外扩到半径 r |
| `rpg:lufinal/fx/corrupt/end` | — | 任意 | 侵染退去 |
| `rpg:lufinal/fx/digest/on` | — | BOSS | 消化破绽：红色裂缝打开 |
| `rpg:lufinal/fx/digest/off` | — | BOSS | 破绽结束 |
| `rpg:lufinal/fx/truth/pop` | x,z | 任意 | 虚妄分身被打中炸开 |
| `rpg:lufinal/fx/shadow_on` | — | BOSS | 真身脚下的影子贴花 |
| `rpg:lufinal/fx/shadow_off` | — | BOSS | 去掉影子 |
| `rpg:lufinal/fx/charge/warn` | yaw | BOSS | 冲锋预警带（朝 yaw 方向） |
| `rpg:lufinal/fx/charge/dash` | — | BOSS | 冲锋中：节段残影（每刻调） |
| `rpg:lufinal/fx/charge/end` | — | BOSS | 冲锋结束 |
| `rpg:lufinal/fx/spew/orb` | x,z | BOSS | 抛出一颗虚空弹落向 (x,z) |
| `rpg:lufinal/fx/spew/boom` | x,z | 任意 | 虚空弹爆炸 |
| `rpg:lufinal/fx/spew/slug` | x,z | BOSS | 甩出虚空蛞蝓落向 (x,z) |
| `rpg:lufinal/fx/puddle/spawn` | id,x,z | 任意 | 虚空斑出现 |
| `rpg:lufinal/fx/puddle/clear` | id | 任意 | 虚空斑消失 |
| `rpg:lufinal/fx/mites/scatter` | — | BOSS | 末影螨散落：紫色碎屑 |
| `rpg:lufinal/fx/mites/link` | — | 末影螨 | 末影螨盛宴：一条紫链把这只螨拖回 |
| `rpg:lufinal/fx/pool/sink` | — | BOSS | 沉入虚空池：涟漪 |
| `rpg:lufinal/fx/pool/rise` | — | BOSS | 从池中跃出 |
| `rpg:lufinal/fx/pool/radius` | r | 任意 | 虚空池半径设为 r（4–12），边缘裂纹外扩 |
| `rpg:lufinal/fx/pull/start` | — | 任意 | 虚空拉扯开始：全场向内流线 |
| `rpg:lufinal/fx/pull/boom` | x,z | 任意 | 外圈爆炸 |
| `rpg:lufinal/fx/pull/end` | — | 任意 | 拉扯结束 |
| `rpg:lufinal/fx/pinwheel/crystal` | id,x,z | 任意 | 升起一块虚空水晶 |
| `rpg:lufinal/fx/pinwheel/crystal_clear` | — | 任意 | 收掉全部水晶 |
| `rpg:lufinal/fx/pinwheel/volley` | n | BOSS | 一圈 n 发能量弹的出手闪光（弹体运动归逻辑） |
| `rpg:lufinal/fx/pinwheel/refract` | x,y,z | 任意 | 能量弹打中水晶折射的一闪 |
| `rpg:lufinal/fx/sins_one/step` | lord | BOSS | 七罪归一：第 lord 柱光链汇向冠冕 |
| `rpg:lufinal/fx/sins_one/burst` | — | BOSS | 七罪归一收尾：冠冕金紫光爆 |
| `rpg:lufinal/fx/enrage/on` | — | BOSS | 狂暴：眼睛转红、裂缝透红光 |
| `rpg:lufinal/fx/sanctify` | — | 玩家 | 逆圣化：魔化光翻成金白 + 脚下圣印 |
| `rpg:lufinal/michael/appear` | n | 任意 | 米迦勒虚影第 n 次出场（1–4）的画面、台词与播报；生效那一刻调 #rpg:lufinal/michael_hit |

## 模型

| 生成 | 动作（`rpg:<key>/anim/<动作>`，as 载体） | 空壳占位 |
| --- | --- | --- |
| `rpg:satan_heart/summon`、`rpg:satan_heart/summon_clone` | idle、walk、pounce、burrow、emerge、stagger | 原版 endermite，放大 5.0 倍，NoAI，tag rpg.luf.placeholder |
| `rpg:eschaton/summon` | spawn、idle、walk、charge、laser_pinwheel、endermite_feast、endermite_scatter、void_pool、void_pull、void_spew、death | 原版 endermite，放大 8.0 倍，NoAI，tag rpg.luf.placeholder |
| `rpg:whisperer/summon` | idle、walk、attack、teleport | 原版 zombie，放大 1.0 倍，NoAI，tag rpg.luf.placeholder |
| `rpg:leaper/summon` | idle、walk、attack、leap、slam | 原版 zombie，放大 1.4 倍，NoAI，tag rpg.luf.placeholder |
