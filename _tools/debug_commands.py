# -*- coding: utf-8 -*-
"""Single source of truth for the public/manual debug command catalogue."""

from html import escape


def command(path, use, prerequisite, effect="局部", risk="常规"):
    return {"command": path, "use": use, "prerequisite": prerequisite,
            "effect": effect, "risk": risk}


LORDS = [
    ("lucifer", "路西法", 1, [("bael", "巴力", "先锋"), ("agares", "阿加雷斯", "猎手"), ("vassago", "瓦沙克", "司祭"), ("samigina", "萨米基纳", "咒使"), ("marbas", "马尔巴士", "处刑者")]),
    ("leviathan", "利维坦", 2, [("valefor", "华利弗", "先锋"), ("amon", "亚蒙", "猎手"), ("barbatos", "巴巴托斯", "司祭"), ("paimon", "派蒙", "咒使"), ("buer", "布耶尔", "处刑者")]),
    ("abaddon", "亚巴顿", 3, [("gusion", "古辛", "先锋"), ("sitri", "西迪", "猎手"), ("beleth", "贝雷特", "司祭"), ("leraje", "列拉金", "咒使"), ("eligos", "艾利欧格", "处刑者")]),
    ("beelzebub", "别西卜", 4, [("zepar", "桀派", "先锋"), ("botis", "布提斯", "猎手"), ("bathin", "巴钦", "司祭"), ("sallos", "塞列欧斯", "咒使"), ("purson", "布松", "处刑者")]),
    ("samael", "萨麦尔", 5, [("marax", "莫拉格斯", "先锋"), ("ipos", "因波斯", "猎手"), ("aim", "艾姆", "司祭"), ("naberius", "纳贝流士", "咒使"), ("glasya_labolas", "格拉夏·拉波拉斯", "处刑者")]),
    ("belial", "贝利尔", 6, [("bune", "布涅", "先锋"), ("ronove", "罗诺比", "猎手"), ("berith", "比利士", "司祭"), ("astaroth", "亚斯塔禄", "咒使"), ("forneus", "佛纽司", "处刑者")]),
    ("mammon", "玛门", 7, [("foras", "佛拉斯", "先锋"), ("asmoday", "阿斯摩太", "猎手"), ("gaap", "盖布", "司祭"), ("furfur", "佛尔佛尔", "咒使"), ("marchosias", "马可西亚斯", "处刑者")]),
]

SYSTEM = [
    command("/function rpg:command/soreboard", "手动补建／修复全部计分项。", "正常由 #minecraft:load 自动执行；仅在初始化异常或独立函数测试时手动调用。", "全存档", "恢复入口"),
    command("/function rpg:command/bossbar", "手动补建四槽恶魔 Boss 血条。", "正常由 #minecraft:load 自动执行；重复执行会出现已存在提示。", "全存档", "恢复入口"),
]

GIVE = [
    command("/function rpg:command/give/box", "发放按类型整理的全套测试潜影盒。", "会发给所有在线玩家（@a）；盒内覆盖当前全部自定义物品，包括世界材料、图纸、罪印碎片、圣徽罪印与传承书。", "全体背包", "群体发放"),
    command("/function rpg:command/give/weapon", "发放全部武器、护甲与药剂。", "会发给所有在线玩家（@a），多人服慎用。", "全体背包", "群体发放"),
    command("/function rpg:command/give/item", "发放属性晶石，以及装备养成的材料、符文与符石。", "会发给所有在线玩家（@a），多人服慎用。", "全体背包", "群体发放"),
    command("/function rpg:command/give/weapon_up_item", "发放六源（信念、希望、不屈、邪念、仇恨、傲慢）。", "会发给所有在线玩家（@a），多人服慎用。", "全体背包", "群体发放"),
    command("/function rpg:command/give/extra", "发放额外／导入内容测试物品。", "会发给所有在线玩家（@a），可能占用较多背包格。", "全体背包", "群体发放"),
    command("/function rpg:command/give/michael", "只发放米迦勒脊骨与米迦勒肋骨（[神圣] 双持圣骸）。", "必须由玩家执行；主手一把、副手一把即触发［骨中之骨］。", "自身背包"),
    command("/function rpg:command/give/armor", "只发放全部护甲（八套，含四套新护甲与神圣套补全）。", "必须由玩家执行；穿齐同一套四件即触发套装加成。", "自身背包"),
    command("/function rpg:command/give/dungeons", "只发放坟墓克星与竖琴弩（Minecraft Dungeons 原作武器）。", "必须由玩家执行。", "自身背包"),
    command("/function rpg:command/give/forge", "只发放装备养成的全部材料、六源、符文与符石各一件。", "必须由玩家执行；副手拿装备、主手拿材料右键，器胚对准灵魂营火右键。", "自身背包"),
    command("/function rpg:inquest/give/all_tools", "发放七罪媒介、仪式工具、三类粉笔和真名残页。", "必须由玩家执行；用于驱魔流程联调。", "自身背包"),
    command("/function rpg:ritual/life_tree/give/all", "发放卡巴拉血契、十源质与真·十字架。", "必须由玩家执行；仅测试／管理入口。", "自身背包"),
]

RESET = [
    command("/function rpg:inquest/reset_self", "重置执行者七柱真名、见证与案件进度。", "必须由目标玩家自己执行；不会重置其他玩家。", "个人档案", "会丢进度"),
    command("/function rpg:inquest/debug/reset_career", "重置执行者驱魔阅历、等级、路线和阶段奖励领取记录。", "必须由目标玩家自己执行。", "个人档案", "会丢进度"),
    command("/function rpg:ritual/life_tree/clear", "清除执行位置 12 格内的生命之树与展示物。", "站在需要清理的法阵附近执行。", "附近实体", "清理"),
    command("/function rpg:ritual/life_tree/clear_all", "清除当前维度所有生命之树与展示物。", "不区分玩家和法阵；仅用于测试服收尾。", "整维度", "全局清理"),
    command("/function rpg:prologue/skip", "跳过执行者的序章：排队的出队，正在打的还原背包送回原处；新手开局里的人直接进正式游戏。",
            "记为打过序章（面板不再显示「序章」，不发米迦勒之羽）；跳过别人用 /execute as <玩家> run function rpg:prologue/skip。", "个人档案", "会丢进度"),
    command("/function rpg:town/admin/prebuild", "把还没建的 20 座城镇和 4 处地标全部排进建造队列，一次建一座、建完自动下一座。",
            "建议没人在线时从服务器控制台执行；先用 Chunky 等插件预生成半径约 4500 格的主世界，选址时就几乎不卡。进度用 /function rpg:town/admin/status 看。", "主世界地形", "会改地形"),
    command("/function rpg:arts/enter", "执行者直接进入格斗模式（主手要拿着武器）。", "平时用双击 F 进入；这条用来测试。", "背包暂存", "常规"),
    command("/function rpg:arts/exit_if", "执行者在格斗模式里就退出，暂存的东西原样还回。", "玩家卡在格斗模式里时：/execute as <玩家> at <玩家> run function rpg:arts/exit_if。", "背包暂存", "常规"),
    command("/function rpg:town/admin/status", "显示城镇建造进度：建好、排队或在建、放弃的数量。", "无。", "只读", "常规"),
    command("/function rpg:locate/help", "查找结构的总入口：运行时建的城镇、地标、林中营地、失乐园各点，以及世界生成结构的 /locate 写法。", "必须由玩家执行；坐标点一下会把传送指令填进聊天框。", "只读", "常规"),
    command("/function rpg:locate/town", "离执行者最近的一座建好的城镇或地标（名字、坐标、直线距离，附带它的林中营地）。", "必须由玩家在主世界执行；城镇在有人走近时才建，没建好的不算。", "只读", "常规"),
    command("/function rpg:locate/list", "列出全部 20 座城镇（连林中营地）和 4 处地标的坐标或建造状态。", "必须由玩家执行。", "只读", "常规"),
    command("/function rpg:locate/landmark", "只列 4 处地标（孤堡、尼古拉城堡、湖畔庄园）。", "必须由玩家执行。", "只读", "常规"),
    command("/function rpg:locate/paradise", "失乐园的伊甸之门与四座河庭坐标，以及找黑石堡垒的 /locate。", "必须由玩家执行。", "只读", "常规"),
    command("/function rpg:guide/keys", "弹出按键速查对话框（设置页「操作速查」同一个）。", "必须由玩家执行。", "只读", "常规"),
    command("/function rpg:guide/how", "弹出执行者当前「下一步」的「怎么做？」对话框。", "必须由玩家执行；眼下没有要做的事时只在聊天栏说一句。", "只读", "常规"),
    command("/function rpg:guide/done/smelt", "把执行者的旅途节点「魂火初炼」记为做到（弹进度 toast）。其他节点把 smelt 换成 guide_spec.NODES 里的键。",
            "必须由玩家执行；撤回用 /advancement revoke @s from rpg:guide/root。", "个人进度", "常规"),
    command("/function rpg:guide/tip/blank", "对执行者说一次情境提示「器胚」（说过就不再说）。其他提示把 blank 换成 guide_spec.TIPS 里的键。",
            "必须由玩家执行；重看要先 /tag @s remove rpg.gd.t.blank。", "聊天栏", "常规"),
    command("/function rpg:bossgen_fx/debug/saul", "在身前 8 格预演扫罗自然出现的画面：征兆 → 宣告 → 登场 → 退场压缩成约 13 秒，不召唤 BOSS。",
            "必须由玩家执行。其他 BOSS 把 saul 换成 jacques、pope、usurper、michael、lucifer、hunt、lord1…lord7。", "附近画面", "常规"),
    command("/function rpg:bossgen_fx/debug/clear", "清掉所有 BOSS 生成的预兆画面。", "预演或测试卡住时使用。", "全部画面", "清理"),
    command("/locate structure #rpg:groves", "找最近的树丛；#rpg:paradise 找失乐园结构，#rpg:remains 找遗骸，#rpg:all 找本包任意结构。", "原版指令，要在结构所在的维度执行。", "只读", "常规"),
]

BOSSES = [
    command("/function rpg:command/setblock", "在脚下布置试炼刷怪笼与宝库。", "站在测试点执行；会替换脚下及上方方块。", "附近方块", "会改地形"),
    command("/function rpg:command/summon", "在脚下生成通用 1000 生命恶魔 Boss 与护卫。", "预先初始化计分板和 Bossbar；两只生物未声明永久，远离后可能自然消失。", "战斗实体", "生成战斗"),
    command("/function rpg:command/summon_devil", "连续召唤七罪领主，再调用一次契约柱位分派入口。", "仅做全阵容压力测试；会生成 8 位十分钟 Boss。第 8 位受 #lord 分数影响，需先执行 /scoreboard players set #lord rpg_fall 0 才能固定为无名者。", "8 位临时 Boss", "高压生成"),
    command("/function rpg:taint/lord", "按全局 #lord 分数召唤对应领主；0 或非 1–7 时召唤无名者。", "这是契约柱位分派入口；需要固定无名者时先执行 /scoreboard players set #lord rpg_fall 0。", "1 位临时 Boss", "生成战斗"),
]
for lord_id, lord_name, lord_no, _minions in LORDS:
    BOSSES.append(command(f"/function rpg:taint/lord{lord_no}", f"在执行位置召唤七罪领主：{lord_name}（700 生命）。", "预先初始化计分板和 Bossbar；不会自动建立驱魔法阵，十分钟后会自行消散。", "临时 Boss", "生成战斗"))
BOSSES.extend([
    command("/function rpg:pope_fight/summon", "在执行位置开始教皇战：圣卫战 → 教皇 → 末影之心。", "同一时间只允许一场；战场半径 40 格，没人满 60 秒判负清场。", "教皇战", "生成战斗"),
    command("/function rpg:pope_fight/debug/boss1", "跳过圣卫战，直接从 Boss 一阶段开始。", "同一时间只允许一场。", "教皇战", "生成战斗"),
    command("/function rpg:pope_fight/debug/boss2", "直接进入 Boss 二阶段（末影之心）。", "同一时间只允许一场。", "教皇战", "生成战斗"),
    command("/function rpg:pact/debug/materials", "给执行者七柱祭品和五职材料。", "逐项给予，背包满时掉在地上。", "七十二柱契约"),
    command("/function rpg:pact/debug/bond", "把执行者的契合度加满。", "需要已立约。", "七十二柱契约"),
    command("/function rpg:pact/debug/up", "让执行者直接升一阶。", "需要已立约，第三阶时无效。", "七十二柱契约"),
    command("/function rpg:pact/debug/lords", "把七位领主记为已被执行者击败。", "只影响真名阶的条件。", "七十二柱契约"),
    command("/function rpg:pope_fight/clear", "清除教皇战的全部实体。", "战斗卡住或测试收尾时使用。", "教皇战", "清理"),
    command("/function rpg:lucifer_boss/summon", "在执行位置开始最终 Boss 路西法：晨星之蛇 → 知善恶树（古龙待做）。", "同一时间只允许一场；战场半径 40 格，没人满 60 秒判负清场。与七罪领主路西法是两个 Boss。", "最终 Boss", "生成战斗"),
    command("/function rpg:lucifer_boss/debug/stage2", "召唤后直接打到一阶段底线，走变身演出进入知善恶树。", "同一时间只允许一场。", "最终 Boss", "生成战斗"),
    command("/function rpg:lucifer_boss/clear", "清除最终 Boss 路西法的全部实体。", "战斗卡住或测试收尾时使用。", "最终 Boss", "清理"),
    command("/function rpg:usurper_boss/summon", "在执行位置开始篡夺者（达里奥·所罗门）战：所罗门之裔 → 篡夺圣灵。", "同一时间只允许一场；战场半径 40 格。", "篡夺者", "生成战斗"),
    command("/function rpg:usurper_boss/debug/stage2", "召唤后直接打到一阶段底线，走变身进入二阶段。", "同一时间只允许一场。", "篡夺者", "生成战斗"),
    command("/function rpg:usurper_boss/clear", "清除篡夺者战的全部实体。", "战斗卡住或测试收尾时使用。", "篡夺者", "清理"),
    command("/function rpg:jacques_boss/summon", "在执行位置开始圣殿大团长雅克战：圣殿之誓 → 火刑柱。", "同一时间只允许一场；战场半径 40 格。", "雅克", "生成战斗"),
    command("/function rpg:jacques_boss/debug/stage2", "召唤后直接打到一阶段底线，走火刑柱变身进入二阶段。", "同一时间只允许一场。", "雅克", "生成战斗"),
    command("/function rpg:jacques_boss/clear", "清除雅克战的全部实体（含大卫的幽灵与召来的圣卫）。", "战斗卡住或测试收尾时使用。", "雅克", "清理"),
    command("/function rpg:jacques_ally/give", "给自己一件圣殿誓约（右键召友军雅克 20 秒，冷却 3 分钟）。", "必须由玩家执行；正常由击败雅克发放。", "雅克", "发放"),
    command("/function rpg:jacques_ally/debug/summon", "在身前召一个友军雅克，不走冷却。", "必须由玩家执行。", "雅克", "生成单位"),
    command("/function rpg:jacques_ally/debug/reset_cd", "清掉自己的圣殿誓约冷却。", "必须由玩家执行。", "雅克"),
    command("/function rpg:jacques_ally/clear", "清掉所有友军雅克。", "测试收尾时使用。", "雅克", "清理"),
    command("/function rpg:merchant/place/smith", "在脚下放一位铁匠，面朝执行者看的方向。", "持久存在，直到用 remove 移走。", "商人", "生成单位"),
    command("/function rpg:merchant/place/mystery", "在脚下放一位神秘商人（每天换一次货），面朝执行者看的方向。", "持久存在，直到用 remove 移走。", "商人", "生成单位"),
    command("/function rpg:merchant/place/luxury", "在脚下放一位奢侈品商人，面朝执行者看的方向。", "持久存在，直到用 remove 移走。", "商人", "生成单位"),
    command("/function rpg:merchant/place/travel", "在脚下放一位迷途商人（不会自己离开），面朝执行者看的方向。", "持久存在，直到用 remove 移走。", "商人", "生成单位"),
    command("/function rpg:merchant/remove", "移走身边 4 格内最近的一位商人。", "连同模型与名牌。", "商人", "清理"),
    command("/function rpg:merchant/admin/travel", "立刻开始「迷途商人」事件。", "会先结束正在进行的事件。", "世界事件"),
    command("/function rpg:events/admin/start_1", "立刻开始「罪潮之夜」事件。", "必须由玩家执行；会先结束正在进行的事件。", "世界事件"),
    command("/function rpg:events/admin/start_2", "立刻开始「坠星」事件。", "必须由玩家执行；会先结束正在进行的事件。", "世界事件"),
    command("/function rpg:events/admin/start_3", "立刻开始「罪仆巡逻」事件。", "必须由玩家执行；会先结束正在进行的事件。", "世界事件"),
    command("/function rpg:events/admin/start_4", "立刻开始「寻宝者」事件。", "必须由玩家执行；会先结束正在进行的事件。", "世界事件"),
    command("/function rpg:events/admin/start_5", "立刻开始「空缺者显现」事件。", "必须由玩家执行；会先结束正在进行的事件。", "世界事件"),
    command("/function rpg:events/admin/end", "结束正在进行的事件。", "没有事件时无效。", "世界事件", "清理"),
    command("/function rpg:saul_boss/summon", "在执行位置开始疯人王扫罗战：十字军大元帅 → 甲碎 → 疯人王。", "同一时间只允许一场；战场半径 40 格。", "扫罗", "生成战斗"),
    command("/function rpg:saul_boss/debug/stage2", "召唤后直接打到一阶段底线，走甲碎演出进入二阶段。", "同一时间只允许一场。", "扫罗", "生成战斗"),
    command("/function rpg:saul_boss/clear", "清除扫罗战的全部实体（含碎甲、蛛网与老战友的幻影）。", "战斗卡住或测试收尾时使用。", "扫罗", "清理"),
    command("/function rpg:daath_fight/summon", "立刻进达阿特试炼（不看阶位与冷却）；已经在里面就退出来。", "必须由玩家执行；单人场地，最多同时十六场。", "达阿特", "生成战斗"),
    command("/function rpg:daath_fight/debug/stage2", "让自己的影子直接到一段底线，走面具演出进二段。", "在场地里执行。", "达阿特", "生成战斗"),
    command("/function rpg:daath_fight/debug/despair", "让自己的影子直接进绝境。", "在场地里执行。", "达阿特", "生成战斗"),
    command("/function rpg:daath_fight/debug/skill/steal", "影子立刻夺械；skill/ 下还有 chain、shoot、guard、step、grab 等各招。", "在场地里执行。", "达阿特", "生成战斗"),
    command("/function rpg:daath_fight/debug/ult/ask", "影子立刻放「问」；ult/ 下还有 reflect、ten、clash、shatter。", "在场地里执行。", "达阿特", "生成战斗"),
    command("/function rpg:daath_fight/clear", "离开达阿特：归还被夺走的东西、送回来处、清场。", "必须由玩家执行。", "达阿特", "清理"),
    command("/function rpg:michael_boss/summon", "在执行位置开始天使长米迦勒战：天使长·谁似神 → 骨中之骨 → 炽天使。", "同一时间只允许一场；战场半径 40 格。", "米迦勒", "生成战斗"),
    command("/function rpg:michael_boss/debug/stage2", "召唤后直接打到一阶段底线，走骨中之骨演出进入二阶段。", "同一时间只允许一场。", "米迦勒", "生成战斗"),
    command("/function rpg:michael_boss/clear", "清除米迦勒战的全部实体（含守望者、骨柱与注视的眼睛）。", "战斗卡住或测试收尾时使用。", "米迦勒", "清理"),
    command("/function rpg:michael/debug/preview", "在脚下放一个不动的米迦勒外观（不是战斗）；preview_watchling 放守望者。", "清掉用 /function rpg:michael/debug/clear。", "米迦勒"),
])

MINIONS = []
for lord_id, lord_name, _lord_no, minions in LORDS:
    MINIONS.append(command(f"/function rpg:minion/summon/{lord_id}/all", f"一次召唤{lord_name}麾下五职罪仆。", "不检查 Boss、二阶段条件与人口上限；用于编队联调。", "持久实体", "生成五名"))
    for minion_id, minion_name, role in minions:
        MINIONS.append(command(f"/function rpg:minion/summon/{lord_id}/{minion_id}", f"单独召唤{lord_name}麾下{role}「{minion_name}」。", "在执行位置生成；可脱离 Boss 独立、永久存活。", "持久实体", "生成单体"))

BOSSGEN = [
    command("/function rpg:bossgen/admin/status", "查看首领调度当前活跃数、圣座空缺、大教堂、异端值与七柱结案进度。", "必须由玩家执行；只读查看。", "只读"),
    command("/function rpg:bossgen/admin/trigger_saul", "走完整调度流程（平地检查、锁排队、预兆三段）对执行者触发疯人王扫罗。", "同样提供 trigger_jacques / trigger_pope / trigger_usurper / trigger_michael / trigger_lucifer。", "首领调度", "生成战斗"),
    command("/function rpg:bossgen/admin/start_hunt", "立刻开启世界事件 7「圣卫追猎」（30 秒预兆 + 三名圣卫 + 480 血追猎官）。", "必须由玩家执行；会先结束正在进行的事件。", "世界事件", "生成战斗"),
    command("/function rpg:bossgen/admin/start_fire_trial", "立刻开启世界事件 8「火刑审判」（雅克带两名圣卫降临）。", "必须由玩家执行；会先结束正在进行的事件。", "世界事件", "生成战斗"),
    command("/function rpg:bossgen/admin/heresy_add5", "给执行者增加 5 点异端值并同步档位提示。", "另有 heresy_set20（直接设为通缉）与 heresy_clear（清零）。", "个人档案"),
    command("/function rpg:bossgen/admin/place_cathedral", "在执行者脚下地表放置圣城大教堂（111×212×162 哥特大教堂，含 32 格深分帧裙边与正门/十字厅/圣座/钟楼标记）。", "需四周区块均已加载；用于无伯大尼时的测试或重建。", "主世界地形", "会改地形"),
    command("/function rpg:bossgen/admin/place_outpost", "在执行者脚下地表放置独立圣殿前哨要塞（75×76×75，自然山丘衔接 + 32 格深分帧裙边与庭院触发点）。", "保留原孤堡；需四周区块均已加载。", "主世界地形", "会改地形"),
    command("/function rpg:bossgen/admin/place_throne_1", "在执行者脚下地表放置第 1 柱路西法的罪之王座（另有 place_throne_2～7；含北方 117×149×117 石中剑巨岩与前方 7 柱献祭坪）。", "需北方 117×117 区块均已加载（视距 ≥ 10）；含 32 格深分帧裙边。", "主世界地形", "会改地形"),
    command("/function rpg:bossgen/admin/vacancy_on", "手动开启为期 7 个游戏日的圣座空缺（另有 vacancy_off 立即结束）。", "空缺期内进大教堂触发篡夺者。", "全存档"),
    command("/function rpg:bossgen/admin/give_medal", "发放十字军旧勋章（另有 give_summons / give_case7 / give_ring / give_feather / give_all_embers / give_all_remains）。", "必须由玩家执行；发放单个召唤道具或整套余烬/遗骸。", "自身背包"),
    command("/function rpg:bossgen/admin/reset_cd", "重置全部首领生成的全服冷却与执行者个人冷却。", "方便连续联调测试。", "首领调度"),
    command("/function rpg:bossgen/admin/clear_all", "取消所有进行中的预兆、清空队列并清扫全部 rpg.bg.fx 视觉实体。", "测试收尾或卡住时使用。", "首领调度", "清理"),
]

CATEGORIES = [
    ("初始化", "首次装包与测试世界基础设施", SYSTEM),
    ("测试物品发放", "优先用潜影盒；@a 群体发放项已单独标注", GIVE),
    ("状态重置与清场", "这些命令会移除个人进度、法阵或展示实体", RESET),
    ("Boss、试炼与军团", "均在执行位置或附近生成实体／方块", BOSSES),
    ("BOSS 自然生成与调度", "rpg:bossgen 首领调度、异端值、事件 7–8、大教堂与七罪王座测试入口", BOSSGEN),
    ("七柱罪仆", "每柱包含一条五职整队命令与五条单体命令", MINIONS),
]
ALL_COMMANDS = [item for _name, _note, items in CATEGORIES for item in items]


def render_html():
    def risk_class(label):
        if label in {"会丢进度", "全局清理", "高压生成"}:
            return "danger"
        if label in {"群体发放", "清理", "会改地形", "生成战斗", "生成军团", "生成五名", "生成单体", "创建实例"}:
            return "warn"
        return "safe"

    def rows_html(items):
        rows = []
        for item in items:
            rows.append('<tr><td class="num"><code>%s</code></td><td><b>%s</b><span class="risk risk-%s">%s</span></td><td>%s<span class="sm">影响：%s</span></td></tr>' % (escape(item["command"]), escape(item["use"]), risk_class(item["risk"]), escape(item["risk"]), escape(item["prerequisite"]), escape(item["effect"])))
        return "".join(rows)

    parts = []
    for name, note, items in CATEGORIES:
        parts.append('<h3 class="sub-h">%s<span class="rolls">%s · %d 条</span></h3>' % (escape(name), escape(note), len(items)))
        if name == "七柱罪仆":
            parts.append('<div class="debug-lords"><p class="dim">按柱位展开；每组先列五职整队入口，再列五条单体入口。</p>')
            for index, (_lord_id, lord_name, _lord_no, _minions) in enumerate(LORDS):
                lord_items = items[index * 6:(index + 1) * 6]
                parts.append('<details class="debug-lord"><summary><b>%s麾下</b><span>6 条 · 五职整队／单体</span></summary><div class="tw debug-table"><table><thead><tr><th>可复制指令</th><th>用途</th><th>前置与影响</th></tr></thead><tbody>%s</tbody></table></div></details>' % (escape(lord_name), rows_html(lord_items)))
            parts.append('</div>')
        else:
            parts.append('<div class="tw debug-table"><table><thead><tr><th>可复制指令</th><th>用途</th><th>前置与影响</th></tr></thead><tbody>%s</tbody></table></div>' % rows_html(items))
    return "".join(parts)


def render_markdown():
    out = ["# TRALANCER RPG 调试指令手册", "", f"> 共 {len(ALL_COMMANDS)} 个公开、可手动执行的调试／管理入口。适配 Minecraft Java 1.21.11。", "", "所有命令默认需要开启作弊或拥有管理员权限。带 `@s` 的入口必须由目标玩家自己执行；命令方块或服务器控制台不会自动获得玩家上下文。", "", "本手册只收录设计为人工调用的稳定入口。`*_worker`、每刻 tick、伤害结算、UI 刷新和阶段内部函数不是公共接口，手动执行可能制造半成品状态，因此不列入清单。", ""]
    for name, note, items in CATEGORIES:
        out.extend([f"## {name}", "", note, "", "| 指令 | 用途 | 前置、影响与风险 |", "|---|---|---|"])
        for item in items:
            detail = f'{item["prerequisite"]} 影响：{item["effect"]}；标记：{item["risk"]}。'
            out.append(f'| `{item["command"]}` | {item["use"]} | {detail} |')
        out.append("")
    return "\n".join(out)
