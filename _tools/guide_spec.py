# -*- coding: utf-8 -*-
"""游戏指引的共用文案表（「游戏指引与新手流程 · 优化策划书」，用户 2026-12-04「都按建议，动工」）。

一份数据，三处用：
  add_guide.py        进度谱（原版进度界面「破碎大陆 · 旅途」页签）、面板「下一步」、「怎么做？」对话框、情境提示、按键速查、神父的话
  guide_tutorial.py   图鉴网页「序 · 新手教程」开头的流程总图与「前两小时怎么玩」
  Antigravity         照 NODES[*]["when"] / TIPS[*]["when"] 写触发：做到时调 rpg:guide/done/<键>、第一次遇到时调 rpg:guide/tip/<键>

NODES 的 "done" 是已经有计分能判断的条件（execute if entity @s[...] 的方括号内容）；面板「下一步」用它和进度一起判断。
没有现成计分的节点 done=None，只认进度（等 Antigravity 在触发点调 rpg:guide/done/<键>）。
"""

SITE = "https://fanxing1936.github.io/tralancer-rpg-1.21.11/"

CHAPTERS = [  # (编号, 名, 哥特小注, 图标物品, 一句话)
    (1, "启程", "Departure", "minecraft:campfire", "走完开局，拿到第一件魂火装备。"),
    (2, "故乡", "Hometown", "minecraft:bell", "回到出生的镇子，认识神父、商人与营火工作台。"),
    (3, "野外", "The Wilds", "minecraft:filled_map", "出门：群系、精英、世界事件、失乐园。"),
    (4, "契约与驱魔", "Pact & Rite", "minecraft:enchanted_book", "觉醒圣力或魔力，学会对付恶魔。"),
    (5, "深渊与王冠", "Abyss & Crown", "minecraft:nether_star", "达阿特、BOSS，一路走到王冠。"),
]

# key, 章, 名, 进度说明（怎么做，一句）, 图标, done 条件, 下一步（短句）, 怎么做（去哪 / 拿什么 / 按什么）, 神父的话, 网页锚点
NODES = [
    dict(key="onboard", ch=1, title="踏上破碎大陆", desc="走完开局：名字、身份、锻造教学。", icon="minecraft:name_tag",
         done="scores={rpg_ob=100}", next="走完新手开局。",
         how=("跟着开局的对话框走", "不用准备东西", "按对话框里的按钮"), priest="「孩子，先把名字报上来。」", anchor="t-open"),
    dict(key="prologue", ch=1, title="见证坠落", desc="（可选）打一场序章：天上的那场战争。", icon="minecraft:feather",
         done="scores={rpg_pr_done=1..}", next="（可选）面板「旅程」页打序章。",
         how=("面板「旅程」页「序章」", "四人一组，也可以一个人", "排上队就会传送"), priest="「天上的事，你想听吗？去看一眼也好。」", anchor="t-open"),
    dict(key="smelt", ch=1, title="魂火初炼", desc="用灵魂营火炼出一件装备。", icon="minecraft:soul_campfire",
         done="scores={rpg_gear=1..}", next="手持器胚对准灵魂营火右键，炼出一件装备。",
         how=("任意一堆灵魂营火（普通营火不行）", "器胚和对应的锭", "手持器胚，对着营火右键"), priest="「铁要在魂火里烧过，才认你做主人。」", anchor="t-forge"),
    dict(key="refine", ch=1, title="洗炼与镶嵌", desc="给装备洗一次词条，或镶一枚符文。", icon="minecraft:amethyst_shard",
         done=None, next="副手拿装备、主手拿洗炼钻或符文，右键。",
         how=("站在灵魂营火边", "副手：装备；主手：洗炼钻 / 镀金箔 / 符文", "右键，在对话框里确认"), priest="「好铁也要磨。磨一磨，它就记得你。」", anchor="t-grow"),
    dict(key="tier1", ch=1, title="王国", desc="原质第 1 阶。", icon="minecraft:oak_sapling",
         done="scores={rpg_sef=1..}", next="走完开局就进入第 1 阶 · 王国。",
         how=("面板主页的生命之树", "—", "按 G 打开面板"), priest="「王国是第一阶，也是最后一阶会回头看的地方。」", anchor="t-sef"),

    dict(key="home", ch=2, title="回到故乡", desc="到出生的镇子，找神父报到。", icon="minecraft:red_bed",
         done="scores={rpg_tl_gift=1..}", next="回故乡的教堂，找神父报到，领新人的那份。",
         how=("你出生的那座镇子，教堂门口", "不用带东西", "右键神父，点「报到」"), priest="「回来了？先把新人的那份领了。」", anchor="t-world"),
    dict(key="bench", ch=2, title="营火工作台", desc="在营火工作台做一次锻造、转换或熔铸。", icon="minecraft:smithing_table",
         done=None, next="到镇上的营火工作台，做一次锻造或转换。",
         how=("镇子边上的营火工作台", "材料、图纸、要改的装备", "右键工作台，选页签"), priest="「铁匠的炉子就在镇边，别老在野地里凑合。」", anchor="t-smith"),
    dict(key="trade", ch=2, title="与商人做生意", desc="向商人买一次东西。", icon="minecraft:emerald",
         done=None, next="找镇上的商人买一次东西。",
         how=("镇上的商人，或路上遇到的旅行商人", "货币或徽记", "右键商人"), priest="「商人什么都卖，就是不卖良心。」", anchor="t-world"),
    dict(key="bounty", ch=2, title="接一张悬赏", desc="完成一张悬赏。", icon="minecraft:paper",
         done="scores={rpg_bt_total=1..}", next="面板「旅程」页看今天的悬赏，完成一张。",
         how=("面板「旅程」页「悬赏」", "按悬赏的要求", "每天换一批"), priest="「告示板上的活，够你吃一顿的。」", anchor="t-world"),
    dict(key="pillar", ch=2, title="择柱", desc="原质第 2 阶起选一根主柱：严厉、慈悲或中柱。", icon="minecraft:lodestone",
         done="scores={rpg_pillar=1..3}", next="选一根主柱（面板主页的按钮）。",
         how=("面板主页", "原质到第 2 阶", "点「选择主柱」，三选一，选了不能改"), priest="「三根柱子，三条路。选一根，别回头。」", anchor="t-sef"),

    dict(key="biomes", ch=3, title="见闻", desc="发现 5 个群系（见闻录）。", icon="minecraft:spyglass",
         done=None, next="出镇走走，发现 5 个群系。",
         how=("镇子外面，往哪走都行", "带够口粮和药水", "第一次进一个群系会有初见演出"), priest="「出去看看。这片大陆比你想的碎。」", anchor="t-world"),
    dict(key="elite", ch=3, title="不寻常的敌人", desc="打倒一只精英怪。", icon="minecraft:iron_sword",
         done="scores={rpg_el_kill=1..}", next="打倒一只精英怪（名字前有词缀的那种）。",
         how=("野外，越远越多", "一件洗炼过的武器", "看清它的词缀再打"), priest="「名字前面挂着字的，都不好惹。」", anchor="t-world"),
    dict(key="event", ch=3, title="世界在变", desc="经历一次世界事件：罪潮、坠星、罪仆巡逻……", icon="minecraft:clock",
         done=None, next="等一次世界事件（大约每 10 分钟一掷），参与它。",
         how=("主世界任何地方", "—", "聊天栏会报〖事件〗，跟着去"), priest="「夜里不太平的时候，别躲在屋里。」", anchor="t-world"),
    dict(key="blueprint", ch=3, title="图纸", desc="拿到第一张图纸。", icon="minecraft:map",
         done=None, next="打精英、做事件、开宝库，拿一张图纸。",
         how=("精英、事件、试炼宝库", "—", "图纸拿去营火工作台的「锻造」页"), priest="「图纸比金子值钱，别拿去换酒。」", anchor="t-smith"),
    dict(key="paradise", ch=3, title="失乐园", desc="走进伊甸之门。", icon="minecraft:mangrove_propagule",
         done="scores={rpg_pl_best=0..}", next="面板「旅程」页「失乐园」→「进入」。",
         how=("面板「旅程」页", "建议原质第 2 阶以后", "点「失乐园」再点「进入」"), priest="「伊甸之门后面，是我们失去的东西。」", anchor="t-par"),
    dict(key="arts", ch=3, title="格斗模式", desc="进一次格斗模式，放一次技能。", icon="minecraft:diamond_sword",
         done=None, next="手持锻造过的武器，双击 F 进格斗模式。",
         how=("任何地方", "主手一把锻造过的武器", "双击 F 进，右键放技能，Shift+F 退出"), priest="「剑不是挥的，是教的。去学几招。」", anchor="t-weapon"),

    dict(key="force", ch=4, title="觉醒", desc="原质第 5 阶起觉醒圣力或魔力。", icon="minecraft:blaze_powder",
         done="scores={rpg_force=1..}", next="你可以觉醒了：圣力或魔力。",
         how=("面板「力」页", "原质第 5 阶", "二选一，只有一次"), priest="「圣力拿命换，魔力拿魂换。想好再选。」", anchor="t-sef"),
    dict(key="truename", ch=4, title="真名", desc="完成一次七柱真名调查。", icon="minecraft:writable_book",
         done=None, next="带着圣器，看清一位恶魔的三种招式，记下它的真名。",
         how=("面板「七柱真名调查」", "身上带一件圣器", "亲眼看它放出三种不同的招式"), priest="「知道名字，就有一半的胜算。」", anchor="t-ritual"),
    dict(key="verdict", ch=4, title="裁决", desc="完成一次驱魔裁决：消灭、放逐、封印或契约。", icon="minecraft:iron_chain",
         done="scores={rpg_ex_rites=1..}", next="布好法阵，完成一次驱魔裁决。",
         how=("空缺者出没的地方，或领主降临处", "粉笔、驱魔工具、弱点媒介", "按仪式的四个阶段走完"), priest="「裁决不是杀戮。想清楚你要它去哪。」", anchor="t-lord"),
    dict(key="pact", ch=4, title="七十二柱", desc="签下或拒绝一份契约。", icon="minecraft:written_book",
         done="scores={rpg_pact=1..}", next="拿一本未签名契约书，决定签不签。",
         how=("契约书：罪仆巡逻、商人、七罪之仆身份", "一本未签名契约书", "手持右键，读完再决定"), priest="「签了，它就住进你心里。别以为你能赶它走。」", anchor="t-pact"),
    dict(key="taint", ch=4, title="从堕落里回来", desc="魔化满过一次，又活了下来。", icon="minecraft:wither_rose",
         done=None, next="留意魔化条；满了会有领主从你身上挣出来。",
         how=("HUD 上的魔化条", "驱魔工具，或圣水", "降临的领主十分钟内打倒或驱逐它"), priest="「魔化满了，它会自己出来找你。别等那一天。」", anchor="t-taint"),

    dict(key="daath", ch=5, title="深渊", desc="走过达阿特：和自己的影子打一场。", icon="minecraft:black_dye",
         done="scores={rpg_daath=1}", next="达阿特在等你：面板「原质」页「踏入深渊」。",
         how=("面板「原质」页", "原质第 7 阶", "单人，不掉东西，可以重来"), priest="「深渊里没有敌人，只有你自己。」", anchor="t-sef"),
    dict(key="boss_human", ch=5, title="人的罪", desc="击败扫罗、雅克、教皇或篡夺者中的一位。", icon="minecraft:iron_helmet",
         done=None, next="去找一位人类 BOSS：扫罗、雅克、教皇或篡夺者。",
         how=("战线、孤堡、圣城大教堂", "原质 4 阶以上、锻造过的整套装备", "预兆出现时可以走开避开"), priest="「教廷里的人，有些比恶魔还难缠。」", anchor="t-boss"),
    dict(key="boss_heaven", ch=5, title="天上的战争", desc="击败米迦勒或最终的路西法。", icon="minecraft:elytra",
         done=None, next="去见天上的那两位：米迦勒，或路西法。",
         how=("坠星之夜、高山、火山口", "原质 8 阶以上", "带上你最好的一切"), priest="「天使长和晨星，谁对谁错，你自己去问。」", anchor="t-boss"),
    dict(key="crown", ch=5, title="王冠", desc="原质第 10 阶。", icon="minecraft:golden_helmet",
         done="scores={rpg_sef=10..}", next="把原质走到第 10 阶 · 王冠。",
         how=("面板生命之树", "阅历与装备分（综合能力）", "每阶要走完一条连着它的路径"), priest="「王冠不重。重的是戴上之后。」", anchor="t-sef"),
]
# 两个 BOSS 节点也认已有的首杀计分
BOSS_HUMAN = ["rpg_bk_saul", "rpg_bk_jacques", "rpg_bk_pope", "rpg_bk_usurper"]
BOSS_HEAVEN = ["rpg_bk_michael", "rpg_bk_lucifer"]

# 「下一步」优先级：不在进度里、但要先提醒的几条（条件写成 execute 片段；都是已有计分）
NEXT_EXTRA = [
    ("if score @s rpg_pa_wt = @s rpg_sef", "综合能力够了：先走完一条连着这一阶的路径。"),
]

# 情境提示：key, 什么时候（给 Antigravity）, 提示正文, 锚点
TIPS = [
    ("blank", "第一次拿到器胚 / 冶炼材料", "器胚要在灵魂营火上冶炼，普通营火不行。手持器胚对准营火右键。", "t-forge"),
    ("stone", "第一次持有锻造石", "锻造石按 F 使用，Shift+F 打开技能页。", "t-grow"),
    ("weapon", "第一次手持锻造过的武器", "双击 F 进入格斗模式：1–5 选招、右键放出，Shift+F 退出。", "t-weapon"),
    ("elite", "第一次遇到精英", "名字前带词缀的是精英：词缀决定它的招，打倒了掉材料和图纸碎片。", "t-world"),
    ("blueprint", "第一次拿到图纸", "图纸拿去营火工作台的「锻造」页，配齐材料就能做。", "t-smith"),
    ("taint30", "魔化第一次到 30", "魔化在涨。满了会堕落，再满就有领主从你身上挣出来。圣水和驱魔能压下去。", "t-taint"),
    ("taint60", "魔化第一次到 60", "魔化过半了。签过契约的人，降临的会是那一柱的领主。", "t-taint"),
    ("death", "第一次死亡", "死亡不掉背包。复活在故乡的天使像前；余烬归途也能带你回去。", "t-faq"),
    ("tier2", "到第 2 阶", "可以选主柱了，也可以去失乐园看看（面板「旅程」页）。", "t-sef"),
    ("tier5", "到第 5 阶", "可以觉醒圣力或魔力了（面板「力」页），只有一次机会。", "t-sef"),
    ("tier7", "到第 7 阶", "达阿特在等你：面板「原质」页「踏入深渊」，单人，失败不掉东西。", "t-sef"),
    ("night", "第一次入夜遇到罪潮", "罪潮之夜：怪会更多更凶，打完有额外掉落。不想打就回镇子。", "t-world"),
    ("omen", "第一次遇到 BOSS 预兆", "有东西要来了。走开 64 格可以避开；留下就是一场 BOSS 战。", "t-boss"),
    ("town", "第一次进城镇", "镇上：神父管报到与口粮，商人卖东西，告示板接委托，镇边有营火工作台。", "t-world"),
    ("relic", "第一次拿到圣器 / 罪器", "圣器、罪器有主动技：手持右键。圣器会吃生命力，罪器会涨魔化。", "t-taint"),
    ("rite", "第一次拿到驱魔工具", "驱魔的第一步是调查真名：带着圣器，看清恶魔的三种招式。", "t-ritual"),
    ("pactbook", "第一次拿到未签名契约书", "签了契约，恶魔借你力量，也借你的身体。读完代价再签。", "t-pact"),
]

KEYS = [  # 组, [(按键, 作用)]
    ("常用", [("G", "打开玩家面板（或暂停菜单「玩家面板」）"), ("L", "旅途进度谱：整个游戏的流程"),
              ("右键神父", "听听下一步该做什么")]),
    ("锻造", [("右键灵魂营火", "手持器胚冶炼装备"), ("副手装备 + 主手材料 右键", "洗炼、镀金、镶嵌"),
              ("F", "使用锻造石"), ("Shift+F", "技能页（锻造石 / 圣徽罪印）")]),
    ("战斗", [("双击 F", "进入格斗模式"), ("1–5 + 右键", "选招、放招"), ("F（格斗模式中）", "换手，放切手技"),
              ("Shift+F（格斗模式中）", "退出格斗模式"), ("右键圣器 / 罪器", "主动技")]),
    ("仪式", [("右键契约书", "读契约、签约"), ("F / Shift+F（手持契约书）", "化身 / 契约界面"),
              ("长按右键余烬归途", "念 5 秒回故乡")]),
]

ROUTE = [  # 图鉴网页「前两小时怎么玩」
    ("走完开局", "名字、身份、锻造教学；可选打一场序章。", "t-open"),
    ("回故乡报到", "教堂门口找神父，领新人的那份和余烬归途。", "t-world"),
    ("炼一整套", "在灵魂营火把器胚炼成装备，副手装备主手材料右键养成。", "t-forge"),
    ("认识镇子", "商人、告示板、营火工作台；接一张悬赏。", "t-world"),
    ("出镇", "第一次进新群系有初见演出；打几只精英拿材料。", "t-world"),
    ("学几招", "手持锻造过的武器双击 F 进格斗模式。", "t-weapon"),
    ("第 2 阶", "选主柱；去失乐园看一眼伊甸之门。", "t-par"),
    ("世界事件", "聊天栏报〖事件〗时跟过去，坠星、罪潮、罪仆巡逻。", "t-world"),
    ("第一张图纸", "精英、事件、宝库里拿，营火工作台锻造。", "t-smith"),
    ("第 5 阶", "觉醒圣力或魔力，开始接触契约与驱魔。", "t-sef"),
]
