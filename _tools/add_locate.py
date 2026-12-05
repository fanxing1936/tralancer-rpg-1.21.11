# -*- coding: utf-8 -*-
"""查找结构（用户 2026-12-03：「把目前生成的这些结构都允许通过指令寻找到」）。

两类结构：
* 世界生成的（树丛、失乐园黑石堡垒与遗骸、末日遗骸）：原版 /locate 本来就能找；这里补结构标签，
  一条 `/locate structure #rpg:groves` 就能找最近的任意树丛。
* 运行时放的（城镇、地标、林中营地、伊甸之门、四座河庭）：/locate 找不到。
  `rpg:locate/*` 从城镇的选址分数（#x<i>/#z<i> rpg_tw，#s<i>=3 建好）和失乐园的固定坐标里读出来。

入口：/function rpg:locate/help
跑在 add_towns.py、add_paradise.py、add_overworld.py 之后（要读它们的表和结构目录）。
"""
import glob
import io
import json
import math
import os
import sys

import rpg_ui_style as ui

DP = sys.argv[1] if len(sys.argv) > 1 else "../rpg"
sys.argv = sys.argv[:2]
import add_towns as T          # noqa: E402  只读表
import add_paradise as PL      # noqa: E402

FUNC = os.path.join(DP, "data", "rpg", "function", "locate")
P = "rpg:locate"
O = "rpg_loc"
TW = T.O
COL = ui.BROADCAST_HOLY
COUNT = [0]


def fn(rel, lines):
    path = os.path.join(FUNC, rel + ".mcfunction")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    COUNT[0] += 1


def wj(rel, doc):
    path = os.path.join(DP, "data", rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)


def J(parts):
    return json.dumps([""] + parts, ensure_ascii=False, separators=(",", ":"))


def seg(text, colour=ui.BROADCAST_BODY, bold=False, **extra):
    return ui.comp(text, colour, bold, **extra)


TAG = seg("〖查找〗", COL, True)


def say(text):
    return "tellraw @s " + J([TAG, seg(ui.GAP + text)])


def sc(name, obj):
    return {"score": {"name": name, "objective": obj}, "color": ui.BROADCAST_NAME, "bold": False, "italic": False}


def tp_link(label, cmd, tip="点一下把传送指令填进聊天框（需要管理员权限）"):
    return seg(label, ui.BROADCAST_GLOSS, False, underlined=True,
               click_event={"action": "suggest_command", "command": cmd},
               hover_event={"action": "show_text", "value": tip})


def run_link(label, cmd):
    return seg(label, ui.BROADCAST_NAME, True,
               click_event={"action": "run_command", "command": cmd},
               hover_event={"action": "show_text", "value": cmd})


# ============================================================================ 世界生成结构：标签
def structure_tags():
    root = os.path.join(DP, "data", "rpg", "worldgen", "structure")
    ids = sorted("rpg:" + os.path.relpath(p, root)[:-5].replace(os.sep, "/") for p in glob.glob(os.path.join(root, "**", "*.json"), recursive=True))
    groups = {"groves": [s for s in ids if s.startswith("rpg:ow/grove_")],
              "paradise": [s for s in ids if s.startswith("rpg:paradise")],
              "remains": [s for s in ids if s.endswith("/remains")],
              "all": ids}
    for k, v in groups.items():
        wj("rpg/tags/worldgen/structure/%s.json" % k, {"values": v})
    return ids, groups


# ============================================================================ 城镇、地标、营地
def towns():
    out = []
    for t in T.towns():
        a = math.radians((t["i"] * 137.5) % 360)
        camp = None if t.get("lm") else (round(T.CAMP_R[1] * math.cos(a)), round(T.CAMP_R[1] * math.sin(a)))
        sub = t.get("sub") or "%s · %s" % (T.NATIONS[t["nation"]], T.KIND[t["type"]])
        out.append(dict(i=t["i"], zh=t["zh"], en=t["en"], sub=sub, camp=camp, lm=bool(t.get("lm"))))
    return out


def town_fns(ts):
    for t in ts:
        i = t["i"]
        fn("t/d%d" % i, ["# 到 %s 的距离平方（as 玩家，#px/#pz 已存）" % t["zh"],
                         "scoreboard players operation #dx %s = #x%d %s" % (O, i, TW), "scoreboard players operation #dx %s -= #px %s" % (O, O),
                         "scoreboard players operation #dx %s *= #dx %s" % (O, O),
                         "scoreboard players operation #dz %s = #z%d %s" % (O, i, TW), "scoreboard players operation #dz %s -= #pz %s" % (O, O),
                         "scoreboard players operation #dz %s *= #dz %s" % (O, O),
                         "scoreboard players operation #dx %s += #dz %s" % (O, O),
                         "execute if score #dx %s < #best %s run scoreboard players set #bi %s %d" % (O, O, O, i),
                         "execute if score #dx %s < #best %s run scoreboard players operation #best %s = #dx %s" % (O, O, O, O)])
        # 一行：名字、副标题、坐标（点击填传送指令）
        line = ["$tellraw @s " + J([TAG, seg(ui.GAP), seg(t["zh"], ui.BROADCAST_NAME, True), seg(" " + ui.fraktur(t["en"]), ui.BROADCAST_GLOSS),
                                    seg("  " + t["sub"] + "  "), tp_link("$(x), $(z)", "/execute in minecraft:overworld run spreadplayers $(x) $(z) 0 1 false @s"),
                                    seg("  $(d)")])]
        fn("t/line%d" % i, line)
        if t["camp"]:
            fn("t/camp%d" % i, ["$tellraw @s " + J([TAG, seg(ui.GAP + "　└ "), seg("林中营地", ui.BROADCAST_NAME, True),
                                                     seg("  约 "), tp_link("$(cx), $(cz)", "/execute in minecraft:overworld run spreadplayers $(cx) $(cz) 0 1 false @s"),
                                                     seg("（±30 格）")])])
        show = ["# 显示 %s（建好的）：坐标装进 storage 再走宏" % t["zh"],
                "execute store result storage rpg:locate m.x int 1 run scoreboard players get #x%d %s" % (i, TW),
                "execute store result storage rpg:locate m.z int 1 run scoreboard players get #z%d %s" % (i, TW),
                'data modify storage rpg:locate m.d set value ""',
                "execute if score #mode %s matches 1 run function %s/dist" % (O, P)]
        if t["camp"]:
            show += ["scoreboard players operation #t %s = #x%d %s" % (O, i, TW), "scoreboard players add #t %s %d" % (O, t["camp"][0]) if t["camp"][0] >= 0 else
                     "scoreboard players remove #t %s %d" % (O, -t["camp"][0]),
                     "execute store result storage rpg:locate m.cx int 1 run scoreboard players get #t %s" % O,
                     "scoreboard players operation #t %s = #z%d %s" % (O, i, TW), "scoreboard players add #t %s %d" % (O, t["camp"][1]) if t["camp"][1] >= 0 else
                     "scoreboard players remove #t %s %d" % (O, -t["camp"][1]),
                     "execute store result storage rpg:locate m.cz int 1 run scoreboard players get #t %s" % O]
        show += ["function %s/t/line%d with storage rpg:locate m" % (P, i)]
        if t["camp"]:
            show += ["function %s/t/camp%d with storage rpg:locate m" % (P, i)]
        fn("t/show%d" % i, show)
        st = {0: "还没选址（有人走近才会建）", 1: "排队中", 2: "正在建", 4: "附近找不到平地，放弃了", 5: "等着重修"}
        fn("t/state%d" % i, ["execute if score #s%d %s matches 3 run return run function %s/t/show%d" % (i, TW, P, i)] +
           ["execute if score #s%d %s matches %d run return run tellraw @s %s" % (i, TW, k, J([TAG, seg(ui.GAP), seg(t["zh"], ui.BROADCAST_NAME, True),
                                                                                              seg("  " + t["sub"] + "  "), seg(v, ui.MUTED)]))
            for k, v in st.items()] +
           ["tellraw @s " + J([TAG, seg(ui.GAP), seg(t["zh"], ui.BROADCAST_NAME, True), seg("  " + t["sub"] + "  "), seg(st[0], ui.MUTED)])])


def common_head(need_ow=True):
    out = ["scoreboard objectives add %s dummy" % O]
    if need_ow:
        out += ["execute unless dimension minecraft:overworld run return run " + say("城镇、地标和林中营地都在主世界；回主世界再查。")]
    return out


def sqrt_fn():
    """#best 开平方 → storage m.d「· 约 N 格」（牛顿法，固定 16 步）。"""
    out = ["# #best（距离平方）开平方，写进 rpg:locate m.d",
           "scoreboard players operation #r %s = #best %s" % (O, O),
           "execute if score #r %s matches ..1 run return run data modify storage rpg:locate m.d set value \"· 就在这里\"" % O,
           "scoreboard players set #g %s 8192" % O, "scoreboard players set #2 %s 2" % O]
    for _ in range(16):
        out += ["scoreboard players operation #q %s = #r %s" % (O, O), "scoreboard players operation #q %s /= #g %s" % (O, O),
                "scoreboard players operation #g %s += #q %s" % (O, O), "scoreboard players operation #g %s /= #2 %s" % (O, O)]
    out += ["execute store result storage rpg:locate m.n int 1 run scoreboard players get #g %s" % O,
            "function %s/dist_str with storage rpg:locate m" % P]
    fn("dist", out)
    fn("dist_str", ['$data modify storage rpg:locate m.d set value "· 约 $(n) 格"'])


def entry_fns(ts):
    # 最近的一座（城镇与地标一起比）
    near = common_head() + [
        "execute store result score #px %s run data get entity @s Pos[0]" % O,
        "execute store result score #pz %s run data get entity @s Pos[2]" % O,
        "scoreboard players set #best %s 2147483647" % O, "scoreboard players set #bi %s 0" % O, "scoreboard players set #mode %s 1" % O]
    near += ["execute if score #s%d %s matches 3 run function %s/t/d%d" % (t["i"], TW, P, t["i"]) for t in ts]
    near += ["execute if score #bi %s matches 0 run return run " % O + say("还没有建好的城镇或地标。城镇在有人走近时才选址建造，管理员可以用 rpg:town/admin/prebuild 一次排完。"),
             say("离你最近的：")]
    near += ["execute if score #bi %s matches %d run function %s/t/show%d" % (O, t["i"], P, t["i"]) for t in ts]
    fn("town", near)
    # 全部
    lst = common_head(False) + ["scoreboard players set #mode %s 0" % O,
                                "tellraw @s " + J([TAG, seg(ui.GAP), seg("城镇", ui.BROADCAST_NAME, True), seg("（主世界；坐标是镇中心，点一下填传送指令）")])]
    lst += ["function %s/t/state%d" % (P, t["i"]) for t in ts if not t["lm"]]
    lst += ["tellraw @s " + J([TAG, seg(ui.GAP), seg("地标", ui.BROADCAST_NAME, True)])]
    lst += ["function %s/t/state%d" % (P, t["i"]) for t in ts if t["lm"]]
    fn("list", lst)
    fn("landmark", common_head(False) + ["scoreboard players set #mode %s 0" % O,
                                         "tellraw @s " + J([TAG, seg(ui.GAP), seg("地标", ui.BROADCAST_NAME, True), seg("（主世界）")])] +
       ["function %s/t/state%d" % (P, t["i"]) for t in ts if t["lm"]])


def paradise_fns():
    D = PL.DIM
    out = ["scoreboard objectives add %s dummy" % O,
           "tellraw @s " + J([TAG, seg(ui.GAP), seg("失乐园", ui.BROADCAST_NAME, True), seg(" " + ui.fraktur("Paradise Lost"), ui.BROADCAST_GLOSS),
                              seg("（维度 %s；坐标固定，点一下填传送指令）" % D)]),
           "tellraw @s " + J([TAG, seg(ui.GAP + "伊甸之门  "), tp_link("0, 0", "/" + PL.LAND)])]
    for k, c in sorted(PL.COURTS.items()):
        out.append("tellraw @s " + J([TAG, seg(ui.GAP), seg(c[0] + "河庭", ui.BROADCAST_NAME, True), seg(" " + ui.fraktur(c[1]), ui.BROADCAST_GLOSS),
                                      seg("  灾厄  " if c[4] else "  "), tp_link("%d, %d" % (c[2], c[3]), "/execute in %s run tp @s %d.5 %d %d.5" % (D, c[2], PL.FLOOR + 1, c[3] + 25))]))
    out.append("tellraw @s " + J([TAG, seg(ui.GAP + "黑石堡垒（世界生成，散在灰烬边境）："),
                                  tp_link("在失乐园里找最近的一座", "/execute in %s run locate structure rpg:paradise/fortress" % D, "点一下把 /locate 填进聊天框")]))
    fn("paradise", out)


def abyss_fn():
    """无底坑（路西法终战战场）：坐标由世界生成写死（overworld_world.ABYSS），直接报坑心。"""
    import overworld_world as OW
    cx, cz, y = int(round(OW.ABYSS[0] * 1000)), int(round(OW.ABYSS[1] * 1000)), OW.AB_FLOOR_Y
    out = common_head(False) + [
        'data modify storage rpg:locate m.d set value ""',
        "execute unless dimension minecraft:overworld run return run function %s/abyss_line with storage rpg:locate m" % P,
        "execute store result score #px %s run data get entity @s Pos[0]" % O,
        "execute store result score #pz %s run data get entity @s Pos[2]" % O,
        "scoreboard players set #best %s %d" % (O, cx), "scoreboard players operation #best %s -= #px %s" % (O, O),
        "scoreboard players operation #best %s *= #best %s" % (O, O),
        "scoreboard players set #t %s %d" % (O, cz), "scoreboard players operation #t %s -= #pz %s" % (O, O),
        "scoreboard players operation #t %s *= #t %s" % (O, O), "scoreboard players operation #best %s += #t %s" % (O, O),
        "function %s/dist" % P,
        "function %s/abyss_line with storage rpg:locate m" % P]
    fn("abyss", out)
    fn("abyss_line", ["$tellraw @s " + J([TAG, seg(ui.GAP), seg("无底坑", ui.BROADCAST_NAME, True), seg(" " + ui.fraktur("The Abyss"), ui.BROADCAST_GLOSS),
                                          seg("  坑底正中  "), tp_link("%d, %d, %d" % (cx, y, cz), "/execute in minecraft:overworld run tp @s %d.5 %d %d.5" % (cx, y, cz)),
                                          seg("  $(d)"), seg("（紧挨火山的西麓；群系 rpg:abyss）", ui.MUTED)])])


def help_fn(ids, groups):
    lines = ["scoreboard objectives add %s dummy" % O,
             "tellraw @s " + J([TAG, seg(ui.GAP), seg("查找结构", ui.BROADCAST_NAME, True), seg(" " + ui.fraktur("Locate"), ui.BROADCAST_GLOSS)]),
             "tellraw @s " + J([TAG, seg(ui.GAP + "运行时建的（/locate 找不到）：")]),
             "tellraw @s " + J([TAG, seg(ui.GAP + "　"), run_link("[最近的城镇]", "/function %s/town" % P), seg("  "),
                                run_link("[全部城镇与营地]", "/function %s/list" % P), seg("  "), run_link("[地标]", "/function %s/landmark" % P), seg("  "),
                                run_link("[失乐园]", "/function %s/paradise" % P), seg("  "), run_link("[无底坑]", "/function %s/abyss" % P)]),
             "tellraw @s " + J([TAG, seg(ui.GAP + "世界生成的（原版 /locate，在结构所在维度执行）：")])]
    tags = [("#rpg:groves", "任意树丛"), ("#rpg:paradise", "失乐园结构"), ("#rpg:remains", "遗骸"), ("#rpg:all", "本包全部")]
    lines.append("tellraw @s " + J([TAG, seg(ui.GAP + "　")] + sum([[tp_link(label, "/locate structure " + tag, "点一下把 /locate 填进聊天框"), seg("  ")] for tag, label in tags], [])))
    lines.append("tellraw @s " + J([TAG, seg(ui.GAP + "　单个结构：/locate structure <id>，共 %d 个（%s 等）" % (len(ids), "、".join(ids[:3])))]))
    fn("help", lines)


def main():
    ids, groups = structure_tags()
    ts = towns()
    town_fns(ts)
    sqrt_fn()
    entry_fns(ts)
    paradise_fns()
    abyss_fn()
    help_fn(ids, groups)
    print("locate: %d functions, %d structures tagged, %d towns/landmarks" % (COUNT[0], len(ids), len(ts)))


if __name__ == "__main__":
    main()
