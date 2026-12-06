# -*- coding: utf-8 -*-
"""城镇、林中营地、地标：原版式世界生成 + 玩家走近时的激活（2026-12-06 起；用户「直接写成原版那种生成方式，只要房子在地里都好说」
「是所有结构都改成这样的」）。原来那套运行时选址、forceload、削平町地的代码整个删掉了。

- 结构本身：town_wg.py（27 种镇 = 3 镇型 × 3 摆法 × 3 材质，同心环 26 个镇位；营地、地标各一个 random_spread）。
- 运行时：town_wg_rt.py（rpg:town/w/...）。开服普查 locate 出每座镇的中心，每环 10 座分给 10 个国家，写 #x<i> #z<i> #s<i>；
  玩家走近时激活：补地基、清树、铺土径，锚点贴地，#s<i> 3，跑 #rpg:town_built 放人。不 forceload。
- 这里：故乡（开局分国家、黑幕里等故乡激活好再落地）、进镇标题、镇内不刷敌对怪、孤堡站岗、旧存档迁移。

#s<i>：1 有镇（还没激活）、3 建好、4 这个镇位没有镇（普查时环上那一格落在海里或崖上）。
镇型每个世界随机（同一个镇位按群系挑材质，按权重挑镇型与摆法），建好时记到 #ty<i>（0 乡村 1 小城 2 渡口）。

python add_towns.py ../rpg
"""
import io
import json
import os
import shutil
import sys

import rpg_ui_style as ui
from display_mob import hook_tag
import town_layout as L
from town_layout import NATIONS, KIND, LANDMARKS, LAYOUTS, towns  # noqa: F401  （add_locate、guide_towns 从这里读表）

DP = sys.argv[1] if len(sys.argv) > 1 else "../rpg"
HERE = os.path.dirname(os.path.abspath(__file__))
STRUCT = L.STRUCT
FUNC = os.path.join(DP, "data", "rpg", "function")
P = "rpg:town"
O = "rpg_tw"
COUNT = [0]
HOLD_MAX = 60      # 故乡还没激活好时，新玩家在黑幕里最多等几秒（用户 2026-12-04「先放人，建好再通知」）
TYPES = ["wheat", "fief", "ferry"]
GOLD_NAME = ui.BROADCAST_NAME


def J(c):
    return json.dumps(c, ensure_ascii=False, separators=(",", ":"))


def T(text, colour=ui.BROADCAST_BODY, bold=False):
    return {"text": text, "color": colour, "bold": bold, "italic": False}


def fn(name, lines):
    path = os.path.join(FUNC, "town", name + ".mcfunction")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    COUNT[0] += 1


def wj(rel, doc):
    path = os.path.join(DP, "data", rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)


def hook_tag_custom(name, values):
    path = os.path.join(DP, "data", "rpg", "tags", "function", name + ".json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path):
        with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump({"values": values}, fh, indent=1)


def unhook(name, entries):
    """从 minecraft:load / tick 里拿掉旧版的入口（函数已经不在了，留着整个标签都会加载失败）。"""
    tag = os.path.join(DP, "data", "minecraft", "tags", "function", name + ".json")
    doc = json.load(io.open(tag, encoding="utf-8"))
    doc["values"] = [v for v in doc["values"] if v not in entries]
    with io.open(tag, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)


# ============================================================================ 标题
def title_fn(t, home, ty=None):
    if t.get("lm"):
        return ["title @s times 10 50 20", "title @s subtitle " + J(["", T(t["sub"], ui.BROADCAST_BODY), T("  " + ui.fraktur(t["en"]), ui.BROADCAST_GLOSS)]),
                "title @s title " + J(["", T(t["zh"], GOLD_NAME, True)])]
    sub = [T("%s · %s" % (NATIONS[t["nation"]], KIND[ty]), ui.BROADCAST_BODY), T("  " + ui.fraktur(t["en"]), ui.BROADCAST_GLOSS)]
    if home:
        sub = [T("故乡 · ", ui.BROADCAST_HOLY, True)] + sub
    return ["title @s times 10 50 20", "title @s subtitle " + J([""] + sub), "title @s title " + J(["", T(t["zh"], GOLD_NAME, True)])]


def titles(info):
    N = sorted(info)
    fn("title", ["execute if score #w %s matches -1 run return run function %s/ti/empty" % (O, P)] +
       ["execute if score #w %s matches %d run return run function %s/ti/%d" % (O, i, P, i) for i in N])
    fn("title_home", ["execute if score #w %s matches %d run return run function %s/ti/h%d" % (O, i, P, i) for i in N if not info[i].get("lm")])
    fn("ti/empty", ["title @s times 10 50 20", "title @s subtitle " + J(["", T("没有人住的镇子", ui.BROADCAST_BODY), T("  " + ui.fraktur("Empty Town"), ui.BROADCAST_GLOSS)]),
                    "title @s title " + J(["", T("无人的空镇", GOLD_NAME, True)])])
    for i in N:
        t = info[i]
        if t.get("lm"):
            fn("ti/%d" % i, title_fn(t, False))
            continue
        for home in (False, True):
            name = "ti/%s%d" % ("h" if home else "", i)
            fn(name, ["execute if score #ty%d %s matches %d run return run function %s/%s_%s" % (i, O, k, P, name, ty) for k, ty in enumerate(TYPES)] +
               ["function %s/%s_wheat" % (P, name)])
            for ty in TYPES:
                fn("%s_%s" % (name, ty), title_fn(t, home, ty) + (["playsound minecraft:block.bell.use ambient @s ~ ~ ~ 0.6 0.8"] if home else []))


# ============================================================================ 每秒：故乡、标题、安全区、孤堡
def life(info):
    N = sorted(i for i in info if not info[i].get("lm"))
    fn("sec", ["# 每秒：等故乡的人、进镇标题、安全区（rpg:town/load 起的循环）",
               "schedule function %s/sec 20t" % P,
               "execute as @a[tag=rpg.tw.wait] run function %s/home/go" % P,
               "execute as @a[tag=rpg.tw.pend] run function %s/home/pend_check" % P,
               "execute as @a[tag=rpg.ob] unless score @s %s_home matches 1.. run function %s/home/early" % (O, P),
               "execute as @a[gamemode=!spectator] at @s run function %s/where" % P,
               "execute as @a[scores={rpg_ob=100..}] unless score @s %s_home matches 1.. run function %s/home/legacy" % (O, P),
               "execute in minecraft:overworld as @e[type=minecraft:marker,tag=rpg.tw.c] at @s unless score @s %s_ev matches 1.. run function %s/safe" % (O, P),
               "execute in minecraft:overworld run function %s/lm/wake" % P])
    fn("safe", ["# 镇内不刷敌对怪：外来的普通怪直接送走（副本的怪、骑着模型的首领、友军不动）",
                "execute if entity @s[tag=rpg.tw.lm] run return 0",
                "tp @e[type=#rpg:elite_pool,distance=..72,tag=!rpg.tw.ev,tag=!rpg.ally,predicate=!rpg:town/ridden] ~ -400 ~"])
    fn("lm/fort", ["# 孤堡门前（教廷前哨）：四名站岗的圣卫与一位审判官；恶魔阵营的人靠近就醒",
                   "execute positioned ~4 ~ ~2 run function rpg:tower_guard/summon", "execute positioned ~-4 ~ ~2 run function rpg:tower_guard/summon",
                   "execute positioned ~8 ~ ~4 run function rpg:royal_guard/summon", "execute positioned ~-8 ~ ~4 run function rpg:royal_guard/summon",
                   "execute as @e[tag=rpg.hg,distance=..12] run data merge entity @s {NoAI:1b,PersistenceRequired:1b}",
                   "tag @e[tag=rpg.hg,distance=..12] add rpg.lm.guard",
                   'summon minecraft:vindicator ~ ~ ~3 {Tags:["rpg.te.inq","rpg.lm.guard","rpg.lm.inq"],NoAI:1b,PersistenceRequired:1b,CanPickUpLoot:0b,CustomName:%s,active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0,show_particles:0b}],attributes:[{id:"minecraft:max_health",base:160},{id:"minecraft:armor",base:14},{id:"minecraft:attack_damage",base:10}],Health:160f}' % J(T("审判官", "#B8902F", True)),
                   "execute as @e[type=minecraft:vindicator,tag=rpg.lm.inq,distance=..6] at @s run function #rpg:town_dress"])
    fn("lm/wake", ["# 每秒：恶魔阵营的人走近孤堡，站岗的醒过来",
                   "execute as @e[tag=rpg.lm.guard,tag=!rpg.lm.awake] at @s if entity @a[tag=rpg.dm,distance=..20,gamemode=!spectator] run function %s/lm/wake_one" % P])
    fn("lm/wake_one", ["data merge entity @s {NoAI:0b}", "tag @s add rpg.lm.awake",
                       "execute if entity @s[tag=rpg.lm.inq] run tellraw @a[distance=..32] " + J(["", T("〖审判官〗", "#B8902F", True), T(ui.GAP + "孤堡的墙不是为挡恶魔造的，是为挡忘了神的人。", ui.BROADCAST_BODY)])])
    wj("rpg/predicate/town/ridden.json", {"condition": "minecraft:entity_properties", "entity": "this", "predicate": {"passenger": {}}})
    fn("where", ["# 进镇标题（as/at 玩家）；#w -1 = 没人住的空镇（普查分国之外多出来的镇位）",
                 "scoreboard players set #w %s 0" % O,
                 "execute in minecraft:overworld as @e[type=minecraft:marker,tag=rpg.tw.c,distance=..100,limit=1,sort=nearest] run scoreboard players operation #w %s = @s %s_id" % (O, O),
                 "execute if score #w %s matches 0 if entity @e[type=minecraft:marker,tag=rpg.tw.ec,distance=..100] run scoreboard players set #w %s -1" % (O, O),
                 "execute if score #w %s = @s %s_at run return 0" % (O, O),
                 "scoreboard players operation @s %s_at = #w %s" % (O, O),
                 "execute if score #w %s matches 0 run return 0" % O,
                 "execute if score #w %s = @s %s_home run return run function %s/title_home" % (O, O, P),
                 "function %s/title" % P])
    titles(info)
    # ------------------------------------------------------------------ 故乡
    nat = ["# 宏：玩家的国家（rpg:onboard p<id>.nation）→ #nat", '$data modify storage rpg:town n set value "$(nation)"', "scoreboard players set #nat %s -1" % O]
    nat += ['execute if data storage rpg:town {n:"%s"} run scoreboard players set #nat %s %d' % (n, O, k) for k, n in enumerate(NATIONS)]
    fn("home/nation_m", nat)
    fn("home/nation", ["$execute if data storage rpg:onboard p$(id).nation run function %s/home/nation_m with storage rpg:onboard p$(id)" % P])
    fn("home/pick", ["# 抽故乡（as 玩家）：自己国家的两座镇里随机一座；没有国家就全大陆随机",
                     "execute store result storage rpg:onboard tmp.id int 1 run scoreboard players get @s rpg_fg_id",
                     "scoreboard players set #nat %s -1" % O,
                     "function %s/home/nation with storage rpg:onboard tmp" % P,
                     "execute store result score #r %s run random value 0..1" % O,
                     "scoreboard players operation @s %s_home = #nat %s" % (O, O),
                     "scoreboard players add @s %s_home 1" % O,
                     "execute if score #r %s matches 1 run scoreboard players add @s %s_home 10" % (O, O),
                     "execute if score #nat %s matches -1 store result score @s %s_home run random value 1..%d" % (O, O, len(N))])
    fn("home/start", ["# 新手开局结束（as 玩家，原来的「回到出生位置」换成这里）：去故乡",
                      "scoreboard players operation @s %s_gm = @s rpg_ob_gm" % O,
                      "execute unless score @s %s_home matches 1.. run function %s/home/pick" % (O, P), "function %s/home/go" % P])
    fn("home/early", ["# 开局里（as 玩家，还没有故乡）：一抽到国家就定下故乡",
                      "function %s/home/pick" % P,
                      "execute if score #nat %s matches -1 run scoreboard players reset @s %s_home" % (O, O)])
    fn("home/go", ["execute store result storage rpg:town h.i int 1 run scoreboard players get @s %s_home" % O,
                   "function %s/home/go_m with storage rpg:town h" % P])
    fn("home/go_m", ["$execute if score #s$(i) %s matches 3 run return run function %s/home/arrive" % (O, P),
                     "$execute if score #s$(i) %s matches 4 run return run function %s/home/other" % (O, P),
                     "function %s/home/hold" % P])
    fn("home/other", ["# 这个镇位没有镇：换同国的另一座；两座都没有就往后换",
                      "execute if score @s %s_home matches 11.. run return run scoreboard players remove @s %s_home 10" % (O, O),
                      "scoreboard players add @s %s_home 10" % O,
                      "execute store result storage rpg:town h.i int 1 run scoreboard players get @s %s_home" % O,
                      "function %s/home/other_m with storage rpg:town h" % P])
    fn("home/other_m", ["$execute if score #s$(i) %s matches 4 run scoreboard players remove @s %s_home 9" % (O, O),
                        "execute if score @s %s_home matches %d.. run scoreboard players set @s %s_home 1" % (O, len(N) + 1, O)])
    # 故乡还没激活：黑幕里把人（旁观）挪到镇中心上空，镇上的区块加载了它就自己激活（town/w），#s 3 时 home/go → arrive
    fn("home/hold", ["# 故乡还没激活好：黑幕里等（最多 %d 秒），人先挪到镇中心上空，区块加载了镇就会激活" % HOLD_MAX,
                     "scoreboard players add @s %s_hw 1" % O,
                     "execute if score @s %s_hw matches %d.. run return run function %s/home/release" % (O, HOLD_MAX, P),
                     "execute unless entity @s[tag=rpg.tw.wait] run gamemode spectator @s",
                     "tag @s add rpg.tw.wait",
                     "effect give @s minecraft:blindness infinite 0 true",
                     "execute if score #sv %s matches 2 run function %s/home/above with storage rpg:town h" % (O, P),
                     "title @s actionbar " + J(["", T("正在为你的故乡点亮灯火……", ui.BROADCAST_BODY), T("（最多等一分钟，之后先放你去走走）", ui.MUTED)])])
    fn("home/above", ["$execute store result storage rpg:town h.x int 1 run scoreboard players get #x$(i) %s" % O,
                      "$execute store result storage rpg:town h.z int 1 run scoreboard players get #z$(i) %s" % O,
                      "function %s/home/above_tp with storage rpg:town h" % P])
    fn("home/above_tp", ["$execute in minecraft:overworld run tp @s $(x) 260 $(z)"])
    import add_town_life as TL
    fn("home/release", ["# 等太久了：先放人（as 玩家）。回到第一次进服的地方；没有记录就原地缓降",
                        "scoreboard players reset @s %s_hw" % O,
                        "tag @s remove rpg.tw.wait", "tag @s add rpg.tw.pend",
                        "effect clear @s minecraft:blindness", "gamemode survival @s",
                        "execute if score @s %s_gm matches 1 run gamemode creative @s" % O, "execute if score @s %s_gm matches 2 run gamemode adventure @s" % O,
                        "effect give @s minecraft:slow_falling 30 0 true",
                        "execute store result storage rpg:onboard tmp.id int 1 run scoreboard players get @s rpg_fg_id",
                        "function rpg:onboard/back with storage rpg:onboard tmp",
                        "tellraw @s " + J(["", T("〖故乡〗", ui.BROADCAST_HOLY, True), T(ui.GAP + "你的故乡一时还没收拾好。先四处走走吧——等那里亮起灯火会告诉你，复活点会挪过去，再送你一卷余烬归途。", ui.BROADCAST_BODY)])])
    fn("home/pend_check", ["# 先放走的人（as 玩家）：故乡建好了没有",
                           "execute store result storage rpg:town h.i int 1 run scoreboard players get @s %s_home" % O,
                           "function %s/home/pend_m with storage rpg:town h" % P])
    fn("home/pend_m", ["$execute if score #s$(i) %s matches 3 run return run function %s/home/pend_done" % (O, P),
                       "$execute if score #s$(i) %s matches 4 run return run function %s/home/other" % (O, P)])
    done = ["# 故乡建好了（as 玩家，人不在那儿）：通知、复活点挪到天使像前、送一卷余烬归途"]
    for i in N:
        for a in "xyz":
            done.append("execute if score @s %s_home matches %d store result storage rpg:town h.%s int 1 run scoreboard players get #s%s%d %s" % (O, i, a, a, i, O))
    done += ["tag @s remove rpg.tw.pend", "function %s/home/spawn with storage rpg:town h" % P,
             "give @s " + TL.SCROLL, "function #rpg:town_arrive",
             "tellraw @s " + J(["", T("〖故乡〗", ui.BROADCAST_HOLY, True), T(ui.GAP + "你的故乡亮起了灯火。复活点已经挪到天使像前；手里那卷余烬归途，站着念 5 秒就能回去。", ui.BROADCAST_BODY)]),
             "playsound minecraft:block.bell.use master @s ~ ~ ~ 0.8 0.8"]
    fn("home/pend_done", done)
    fn("home/spawn", ["$execute in minecraft:overworld run spawnpoint @s $(x) $(y) $(z)"])
    arr = ["# 到故乡（as 玩家）：复活点设在天使像前"]
    for i in N:
        for a in "xyz":
            arr.append("execute if score @s %s_home matches %d store result storage rpg:town h.%s int 1 run scoreboard players get #s%s%d %s" % (O, i, a, a, i, O))
    arr += ["function %s/home/tp with storage rpg:town h" % P,
            "execute if entity @s[tag=rpg.tw.wait] run function %s/home/unhold" % P,
            "scoreboard players operation @s %s_at = @s %s_home" % (O, O),
            "scoreboard players operation #w %s = @s %s_home" % (O, O),
            "function %s/title_home" % P,
            "function #rpg:town_arrive"]
    fn("home/arrive", arr)
    fn("home/tp", ["$execute in minecraft:overworld run tp @s $(x) $(y) $(z)", "$execute in minecraft:overworld run spawnpoint @s $(x) $(y) $(z)"])
    fn("home/unhold", ["tag @s remove rpg.tw.wait", "scoreboard players reset @s %s_hw" % O, "effect clear @s minecraft:blindness", "gamemode survival @s",
                       "execute if score @s %s_gm matches 1 run gamemode creative @s" % O, "execute if score @s %s_gm matches 2 run gamemode adventure @s" % O])
    fn("home/poll_all", ["execute as @a[tag=rpg.tw.wait] run function %s/home/go" % P,
                         "execute as @a[tag=rpg.tw.pend] run function %s/home/pend_check" % P])
    fn("home/legacy", ["# 老存档：开局早就走完了，没有故乡 → 按国家分一座，不传送，只告诉一声",
                       "function %s/home/pick" % P,
                       "tellraw @s " + J(["", T("〖故乡〗", ui.BROADCAST_HOLY, True), T(ui.GAP + "大陆上有了城镇。你出生的那一座，在你的国家境内；神父会在那里等你。", ui.BROADCAST_BODY)])])
    hook_tag_custom("town_arrive", [])
    hook_tag_custom("camp_built", [])
    # ------------------------------------------------------------------ 加载、旧存档
    fn("load", ["scoreboard objectives add %s dummy" % O] +
       ["scoreboard objectives add %s_%s dummy" % (O, s) for s in ("id", "home", "at", "wait", "hw", "gm", "ev")] + [
        "scoreboard players set #2 %s 2" % O,
        "execute unless score #wgv %s matches 1 run function %s/migrate" % (O, P),
        "function %s/w/load" % P,
        "schedule function %s/sec 20t" % P])
    fn("migrate", ["# 旧版（运行时选址）的计分与队列清掉一次；主世界要重新生成（旧镇的方块和锚点不会自己消失）",
                   "scoreboard players set #wgv %s 1" % O] +
       ["scoreboard players reset #%s%d %s" % (k, i, O) for k in ("s", "x", "z", "sx", "sy", "sz", "fx") for i in range(1, 25)] +
       ["scoreboard players reset #%s %s" % (k, O) for k in ("init", "campv", "qs", "cur", "busy", "sv", "pt")] +
       ["data remove storage rpg:town q", "data remove storage rpg:town pv"])


def tags():
    plants = ["#minecraft:flowers", "#minecraft:saplings", "minecraft:short_grass", "minecraft:tall_grass", "minecraft:fern", "minecraft:large_fern",
              "minecraft:dead_bush", "minecraft:snow", "minecraft:sweet_berry_bush", "minecraft:moss_carpet", "minecraft:leaf_litter", "minecraft:bush",
              "minecraft:firefly_bush", "minecraft:short_dry_grass", "minecraft:tall_dry_grass", "minecraft:brown_mushroom", "minecraft:red_mushroom",
              "minecraft:glow_lichen", "minecraft:vine", "minecraft:sugar_cane", "minecraft:cactus", "minecraft:cactus_flower", "minecraft:bamboo",
              "minecraft:bamboo_sapling", "minecraft:hanging_roots", "minecraft:pink_petals", "minecraft:wildflowers"]
    wj("rpg/tags/block/town_plant.json", {"values": plants})
    wj("rpg/tags/block/town_clear.json", {"values": [v for v in plants if v != "minecraft:snow"] + ["#minecraft:logs", "#minecraft:leaves", "minecraft:brown_mushroom_block",
                                                     "minecraft:red_mushroom_block", "minecraft:mushroom_stem", "minecraft:bee_nest", "minecraft:cocoa",
                                                     "minecraft:mangrove_roots", "minecraft:pale_moss_carpet", "minecraft:pale_hanging_moss"]})
    wj("rpg/tags/block/town_soft.json", {"values": ["minecraft:air", "minecraft:cave_air", "minecraft:water", "#rpg:town_plant", "#minecraft:leaves"]})
    wj("rpg/tags/block/town_wet.json", {"values": ["minecraft:water", "minecraft:lava", "minecraft:ice", "minecraft:packed_ice", "minecraft:blue_ice",
                                                   "minecraft:seagrass", "minecraft:kelp", "minecraft:kelp_plant"]})
    wj("rpg/tags/block/town_pathable.json", {"values": ["minecraft:grass_block", "minecraft:dirt", "minecraft:coarse_dirt", "minecraft:podzol",
                                                        "minecraft:rooted_dirt", "minecraft:mycelium", "minecraft:moss_block", "minecraft:sand",
                                                        "minecraft:red_sand", "minecraft:snow_block", "minecraft:gravel", "minecraft:mud",
                                                        "minecraft:muddy_mangrove_roots", "minecraft:dirt_path", "minecraft:clay"]})


def patch_onboard():
    p = os.path.join(FUNC, "onboard", "finish.mcfunction")
    s = io.open(p, encoding="utf-8").read()
    old = "function rpg:onboard/back with storage rpg:onboard tmp"
    if old in s:
        s = s.replace(old, "function %s/home/start" % P)
        io.open(p, "w", encoding="utf-8", newline="\n").write(s)
    assert "%s/home/start" % P in s, "towns: onboard/finish 里找不到回原位那一行"


def main():
    if os.path.isdir(os.path.join(FUNC, "town")):
        shutil.rmtree(os.path.join(FUNC, "town"))
    old = os.path.join(DP, "data", "rpg", "worldgen", "structure", "town_pad.json")       # 旧版的町地结构
    for rel in ("worldgen/structure/town_pad.json", "worldgen/structure_set/town_pad.json", "worldgen/template_pool/town/pad.json"):
        q = os.path.join(DP, "data", "rpg", rel)
        if os.path.exists(q):
            os.remove(q)
    del old
    import town_wg
    report = town_wg.build(DP)
    info = {t["i"]: t for t in towns()}
    json.dump({str(i): {k: v for k, v in d.items() if k in ("zh", "en", "nation", "lm", "sub", "key")} for i, d in info.items()},
              io.open(os.path.join(HERE, "town_ref", "towns.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    life(info)
    tags()
    patch_onboard()
    unhook("load", ["rpg:town/load2"])
    hook_tag(DP, "load", P + "/load", False)
    hook_tag(DP, "tick", P + "/w/tick", True)
    props = ["pyre", "cage", "grave_a", "grave_b", "candles_a", "candles_b", "cauldron", "bell", "barrel", "crate", "crate_pile", "cart"]
    have = [n for n in props if os.path.exists(os.path.join(FUNC, "town_models", "prop", n + ".mcfunction"))]
    fn("prop", ["# 地下城道具（add_town_models.py 的 rpg:town_models/prop/<名>；构建时还没有的就不放）",
                '$data modify storage rpg:town pn set value "$(n)"'] +
       ['execute if data storage rpg:town {pn:"%s"} run function rpg:town_models/prop/%s' % (n, n) for n in have])
    print("towns: " + "; ".join(report[-2:]))
    print("towns: 运行时 %d 个函数（rpg:town/...，不含 town/w）" % COUNT[0])


if __name__ == "__main__":
    main()
