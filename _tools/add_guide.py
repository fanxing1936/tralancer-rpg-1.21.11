# -*- coding: utf-8 -*-
"""游戏指引的前端（「游戏指引与新手流程 · 优化策划书」，用户 2026-12-04「都按建议，动工」）。

文案全在 guide_spec.py。这里做界面，逻辑入口留成函数给 Antigravity 接：
  rpg:guide/done/<键>   做到一个旅途节点时调用（as 玩家）：给进度，原版弹 toast；一章走完自动点亮章节
  rpg:guide/tip/<键>    第一次遇到某件事时调用（as 玩家）：每人每条只说一次，设置页能关
  rpg:guide/keys        按键速查对话框（开局结束时可以调一次）
做好的：
  原版进度界面新页签「破碎大陆 · 旅途」（rpg:guide/*，5 章 25 节点）
  面板主页「下一步」改读这里的 25 条（先认计分，再认进度）+「怎么做？」对话框
  设置页三个按钮：操作速查、新手提示开关、屏幕目标开关；屏幕目标每 3 分钟在聊天栏提一次（动作栏被魔化 HUD 占着）
  神父对话框打开时，先用神父的口吻说一句下一步
没有现成计分的节点（guide_spec 里 done=None）要等 Antigravity 接好触发后，把 SOFT_LIVE 改成 True，
「下一步」才会提到它们；在那之前跳过，免得卡在一条永远做不完的提示上。
"""
import io
import json
import os
import sys

import guide_spec as G
import rpg_ui_style as ui
from display_mob import hook_tag

DP = sys.argv[1] if len(sys.argv) > 1 else "../rpg"
RP = sys.argv[2] if len(sys.argv) > 2 else None          # 给了资源包才装 GPT 画的章节图标与页签背景
ART = os.path.join(os.path.dirname(os.path.abspath(__file__)), "guide_ref", "art")
FUNC = os.path.join(DP, "data", "rpg", "function")
ADV = os.path.join(DP, "data", "rpg", "advancement", "guide")
P = "rpg:guide"
O = "rpg_gd"
DO = "rpg_gd_do"
ST = "storage rpg:guide"
SOFT_LIVE = False
GOLD, GLOSS, BODY, NAME, MUTED = ui.BROADCAST_HOLY, ui.BROADCAST_GLOSS, ui.BROADCAST_BODY, ui.BROADCAST_NAME, ui.MUTED
COUNT = [0]


def fn(rel, lines):
    path = os.path.join(FUNC, "guide", rel + ".mcfunction")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    COUNT[0] += 1


def read(rel):
    with io.open(os.path.join(FUNC, rel + ".mcfunction"), encoding="utf-8") as fh:
        return fh.read()


def write(rel, text):
    with io.open(os.path.join(FUNC, rel + ".mcfunction"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def wj(path, doc):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)


def T(s, c=BODY, b=False, **extra):
    return ui.comp(s, c, b, **extra)


def J(v):
    return json.dumps(v, ensure_ascii=False, separators=(",", ":"))


def dialog_cmd(doc):
    return "dialog show @s " + J(ui.darken(doc))


def node_done(n):
    """这个节点算不算做到了（execute 的条件片段，可接 unless / if）。"""
    adv = "entity @s[advancements={%s/%s=true}]" % (P, n["key"])
    return adv


# ============================================================================ 进度谱
def install_art():
    """GPT 交来的 ch1..ch5 与 background（_tools/guide_ref/art）：装进资源包；没到就用原版物品和深板岩瓦。"""
    import shutil
    got = {}
    if not RP:
        return got
    for key in ["ch%d" % c[0] for c in G.CHAPTERS] + ["background"]:
        src = os.path.join(ART, key + ".png")
        if not os.path.isfile(src):
            continue
        if key == "background":
            dst = os.path.join(RP, "assets", "rpg", "textures", "gui", "guide_background.png")
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copyfile(src, dst)
            got[key] = "rpg:gui/guide_background"
            continue
        dst = os.path.join(RP, "assets", "rpg", "textures", "item", "guide", key + ".png")
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(src, dst)
        wj(os.path.join(RP, "assets", "rpg", "models", "guide", key + ".json"), {"parent": "minecraft:item/generated", "textures": {"layer0": "rpg:item/guide/" + key}})
        wj(os.path.join(RP, "assets", "rpg", "items", "guide", key + ".json"), {"model": {"type": "minecraft:model", "model": "rpg:guide/" + key}})
        got[key] = "rpg:guide/" + key
    return got


def advancements():
    art = install_art()
    wj(os.path.join(ADV, "root.json"), {
        "criteria": {"t": {"trigger": "minecraft:tick"}},
        "display": {"icon": {"id": "minecraft:compass"}, "title": T("破碎大陆 · 旅途", GOLD, True),
                    "description": T("整个游戏的流程：五章，按顺序走，也可以跳着走。做到的会亮起来。", BODY),
                    "background": art.get("background", "minecraft:block/deepslate_tiles"), "show_toast": False, "announce_to_chat": False},
        "requirements": [["t"]]})
    for c, name, gloss, icon, line in G.CHAPTERS:
        wj(os.path.join(ADV, "ch%d.json" % c), {
            "parent": "%s/root" % P,
            "criteria": {"done": {"trigger": "minecraft:impossible"}},
            "display": {"icon": ({"id": "minecraft:paper", "components": {"minecraft:item_model": art["ch%d" % c]}} if "ch%d" % c in art else {"id": icon}), "title": T("第%s章 · %s" % ("一二三四五"[c - 1], name), GOLD, True),
                        "description": ["", T(ui.fraktur(gloss) + "\n", GLOSS), T(line + "\n", BODY), T("本章节点全部做到时点亮。", MUTED)],
                        "frame": "goal", "show_toast": True, "announce_to_chat": False},
            "requirements": [["done"]]})
    prev = {}
    for n in G.NODES:
        parent = prev.get(n["ch"], "ch%d" % n["ch"])
        h = n["how"]
        wj(os.path.join(ADV, n["key"] + ".json"), {
            "parent": "%s/%s" % (P, parent),
            "criteria": {"done": {"trigger": "minecraft:impossible"}},
            "display": {"icon": {"id": n["icon"]}, "title": T(n["title"], NAME, True),
                        "description": ["", T(n["desc"] + "\n", BODY), T("去哪：", GOLD), T(h[0] + "\n", BODY),
                                        T("拿什么：", GOLD), T(h[1] + "\n", BODY), T("怎么做：", GOLD), T(h[2], BODY)],
                        "frame": "task", "show_toast": True, "announce_to_chat": False},
            "requirements": [["done"]]})
        prev[n["ch"]] = n["key"]
    # 授予：节点 + 本章是否走完
    for n in G.NODES:
        mine = [m["key"] for m in G.NODES if m["ch"] == n["ch"]]
        fn("done/" + n["key"], ["# 旅途节点「%s」做到了（as 玩家）。Antigravity 在触发点调用这里" % n["title"],
                                "advancement grant @s only %s/%s" % (P, n["key"]),
                                "execute if entity @s[advancements={%s}] run advancement grant @s only %s/ch%d"
                                % (",".join("%s/%s=true" % (P, k) for k in mine), P, n["ch"])])


# ============================================================================ 下一步
def next_fns():
    pick = ["# 当前该做的一件事（as 玩家）→ %s nx（文字）与 #k %s（节点序号，0 = 没有）" % (ST, O),
            'data modify %s nx set value ""' % ST, "scoreboard players set #k %s 0" % O]
    for cond, s in G.NEXT_EXTRA:
        pick.append("execute %s run return run data modify %s nx set value %s" % (cond, ST, J(s)))
    for i, n in enumerate(G.NODES, 1):
        if n["key"] == "prologue":
            continue                       # 可选的，不催
        if n["done"] is None and not SOFT_LIVE:
            continue
        cond = "unless " + node_done(n)
        if n["done"]:
            cond += " unless entity @s[%s]" % n["done"]
        if n["key"] == "boss_human":
            cond += "".join(" unless score @s %s matches 1.." % s for s in G.BOSS_HUMAN)
        if n["key"] == "boss_heaven":
            cond += "".join(" unless score @s %s matches 1.." % s for s in G.BOSS_HEAVEN)
        pick.append("execute %s run return run function %s/next/n%d" % (cond, P, i))
        fn("next/n%d" % i, ["scoreboard players set #k %s %d" % (O, i), "data modify %s nx set value %s" % (ST, J(n["next"]))])
    fn("next/pick", pick)
    # 「怎么做？」对话框：当前节点的三行
    how = ["# 「怎么做？」（as 玩家）", "function %s/next/pick" % P,
           "execute if score #k %s matches 0 run return run tellraw @s %s" % (O, J(["", T("〖旅途〗", GOLD, True), T(ui.GAP + "眼下没有要催你的事。按 L 看整张旅途。")]))]
    for i, n in enumerate(G.NODES, 1):
        h = n["how"]
        doc = {"type": "minecraft:notice",
               "title": ["", T("下一步 · ", GOLD, True), T(n["title"], NAME, True), T(" " + ui.fraktur(dict((c[0], c[2]) for c in G.CHAPTERS)[n["ch"]]), GLOSS)],
               "body": [{"type": "minecraft:plain_message", "width": 300, "contents": ["", T(n["next"] + "\n\n", NAME),
                         T("去哪　", GOLD, True), T(h[0] + "\n", BODY), T("拿什么　", GOLD, True), T(h[1] + "\n", BODY),
                         T("怎么做　", GOLD, True), T(h[2] + "\n\n", BODY),
                         T("图鉴里的详细说明 ›", GLOSS, False, click_event={"action": "open_url", "url": G.SITE + "#" + n["anchor"]})]}],
               "action": {"label": T("知道了", GOLD, True)}, "can_close_with_escape": True, "pause": False, "after_action": "close"}
        fn("how/n%d" % i, [dialog_cmd(doc)])
        how.append("execute if score #k %s matches %d run return run function %s/how/n%d" % (O, i, P, i))
    fn("how", how)
    # 屏幕目标：动作栏提一次
    fn("goal", ["function %s/next/pick" % P,
                "execute unless data %s {nx:\"\"} run function %s/goal_m with %s" % (ST, P, ST)])
    # 动作栏每刻都被魔化 HUD 占着（实测 2026-12-04 一闪就被盖掉），所以屏幕目标走聊天栏的一行，带「怎么做？」
    fn("goal_m", ["$tellraw @s " + J(["", T("〖旅途〗", GOLD, True), T(ui.GAP + "下一步　", GOLD, True), T("$(nx)  ", NAME),
                                      T("［怎么做？］", GLOSS, False, click_event={"action": "run_command", "command": "/trigger %s set 200" % DO})])])


def panel_patch():
    """面板主页：原来那几条「下一步」换成这里的 25 条；后面补一个「怎么做？」。"""
    s = read("panel/v2/tree")
    if "%s/next/pick" % P not in s:              # 单独重跑本生成器时已经接过，跳过
        lines = s.rstrip("\n").split("\n")
        a = [i for i, l in enumerate(lines) if l == 'data modify storage rpg:panel nx set value ""']
        b = [i for i, l in enumerate(lines) if "function rpg:panel/v2/next" in l]
        assert a and b and a[0] < b[0], "panel/v2/tree 里找不到「下一步」那一段"
        lines[a[0]:b[0]] = ["# 下一步：读 rpg:guide（add_guide.py）",
                            "function %s/next/pick" % P,
                            "data modify storage rpg:panel nx set from %s nx" % ST]
        write("panel/v2/tree", "\n".join(lines) + "\n")
    s = read("panel/v2/next")
    if "rpg_gd_do" not in s:
        s = s.replace('{"text":"\\n"}]', '{"text":"  "},%s,{"text":"\\n"}]' % J(
            T("［怎么做？］", GLOSS, False, click_event={"action": "run_command", "command": "/trigger %s set 200" % DO})), 1)
        assert "rpg_gd_do" in s, "panel/v2/next 的格式变了"
        write("panel/v2/next", s)
    # 设置页加三个按钮
    s = read("panel/help")
    a = 'data modify storage rpg:panel ui.actions append value {"label":{"text":"称号"'
    if "rpg_gd_do" not in s and a in s:
        i = s.index(a)
        j = s.index("\n", i) + 1
        add = "".join("data modify storage rpg:panel ui.actions append value %s\n" % J({"label": T(l, GOLD, True), "action": {"type": "minecraft:run_command", "command": "/trigger %s set %d" % (DO, v)}})
                      for l, v in (("操作速查", 100), ("新手提示", 101), ("屏幕目标", 102)))
        s = s[:j] + add + s[j:]
        write("panel/help", s)
    elif "rpg_gd_do" not in s:
        print("guide: [warn] 设置页没找到「称号」按钮，速查与开关按钮没加上")


# ============================================================================ 情境提示
def tips():
    for key, when, body, anchor in G.TIPS:
        fn("tip/" + key, ["# 情境提示「%s」（as 玩家）：%s时调用；每人只说一次，设置页能关" % (key, when),
                          "execute if entity @s[tag=rpg.gd.tips_off] run return 0",
                          "execute if entity @s[tag=rpg.gd.t.%s] run return 0" % key,
                          "tag @s add rpg.gd.t.%s" % key,
                          "tellraw @s " + J(["", T("〖提示〗", GOLD, True), T(ui.GAP + body + "  ", BODY),
                                             T("了解更多 ›", GLOSS, False, click_event={"action": "open_url", "url": G.SITE + "#" + anchor},
                                               hover_event={"action": "show_text", "value": T("打开图鉴网页里的详细说明", BODY)})]),
                          "playsound minecraft:block.note_block.chime master @s ~ ~ ~ 0.5 1.4"])


# ============================================================================ 按键速查
def keys():
    body = []
    for group, rows in G.KEYS:
        contents = ["", T(group + "\n", GOLD, True)]
        for k, v in rows:
            contents += [T(k, NAME, True), T("　" + v + "\n", BODY)]
        body.append({"type": "minecraft:plain_message", "width": 320, "contents": contents})
    doc = {"type": "minecraft:notice", "title": ["", T("操作速查", GOLD, True), T(" " + ui.fraktur("Controls"), GLOSS)],
           "body": body, "action": {"label": T("知道了", GOLD, True)}, "can_close_with_escape": True, "pause": False, "after_action": "close"}
    fn("keys", ["# 按键速查（as 玩家）", dialog_cmd(doc), "tag @s add rpg.gd.keys_seen"])
    fn("keys_once", ["# 开局结束时可以调一次：只弹第一次", "execute if entity @s[tag=rpg.gd.keys_seen] run return 0", "function %s/keys" % P])


# ============================================================================ 神父
def priest():
    out = ["# 神父对话框打开前（as 玩家）：用神父的口吻说一句下一步", "function %s/next/pick" % P]
    for i, n in enumerate(G.NODES, 1):
        out.append("execute if score #k %s matches %d run return run tellraw @s %s"
                   % (O, i, J(["", T("〖神父〗", GOLD, True), T(" " + ui.fraktur("Father"), GLOSS), T(ui.GAP + n["priest"])])))
    out.append("tellraw @s " + J(["", T("〖神父〗", GOLD, True), T(ui.GAP + "「愿你平安。路还长，慢慢走。」")]))
    fn("priest", out)
    rel = "town/life/d/priest"
    if os.path.exists(os.path.join(FUNC, rel + ".mcfunction")):
        s = read(rel)
        if "rpg:guide/priest" not in s:
            write(rel, "function %s/priest\n" % P + s)
    else:
        print("guide: [warn] 没有 town/life/d/priest，神父的话没接上")


# ============================================================================ 运行
def runtime():
    fn("load", ["scoreboard objectives add %s trigger" % DO, "scoreboard objectives add %s dummy" % O,
                "schedule function %s/sec 20t replace" % P])
    hook_tag(DP, "load", P + "/load", False)
    fn("sec", ["schedule function %s/sec 20t replace" % P,
               "scoreboard players enable @a %s" % DO,
               "execute as @a[scores={%s=1..}] at @s run function %s/do" % (DO, P),
               "scoreboard players add #t %s 1" % O,
               "execute if score #t %s matches 180.. run function %s/goal_all" % (O, P)])
    fn("goal_all", ["scoreboard players set #t %s 0" % O,
                    "# 新玩家（开局走完、原质 2 阶以下）默认开；打开开关的人一直开；关掉的人不提",
                    "execute as @a[tag=rpg.gd.goal_on,gamemode=!spectator] run function %s/goal" % P,
                    "execute as @a[tag=!rpg.gd.goal_on,tag=!rpg.gd.goal_off,scores={rpg_ob=100,rpg_sef=..2},gamemode=!spectator] run function %s/goal" % P])
    say = lambda s: "tellraw @s " + J(["", T("〖旅途〗", GOLD, True), T(ui.GAP + s)])
    fn("do", ["scoreboard players operation #v %s = @s %s" % (O, DO), "scoreboard players set @s %s 0" % DO,
              "execute if score #v %s matches 100 run return run function %s/keys" % (O, P),
              "execute if score #v %s matches 200 run return run function %s/how" % (O, P),
              "execute if score #v %s matches 101 if entity @s[tag=rpg.gd.tips_off] run return run function %s/tips_on" % (O, P),
              "execute if score #v %s matches 101 run return run function %s/tips_off" % (O, P),
              "execute if score #v %s matches 102 run return run function %s/goal_toggle" % (O, P)])
    fn("tips_on", ["tag @s remove rpg.gd.tips_off", say("新手提示：开。第一次遇到的事会在聊天栏提一句。")])
    fn("tips_off", ["tag @s add rpg.gd.tips_off", say("新手提示：关。")])
    fn("goal_toggle", ["execute if entity @s[tag=rpg.gd.goal_on] run return run function %s/goal_off" % P,
                       "execute if entity @s[tag=rpg.gd.goal_off] run return run function %s/goal_on" % P,
                       "execute if score @s rpg_sef matches ..2 run return run function %s/goal_off" % P,
                       "function %s/goal_on" % P])
    fn("goal_on", ["tag @s remove rpg.gd.goal_off", "tag @s add rpg.gd.goal_on", say("屏幕目标：开。每三分钟在聊天栏提一次下一步。"), "function %s/goal" % P])
    fn("goal_off", ["tag @s remove rpg.gd.goal_on", "tag @s add rpg.gd.goal_off", say("屏幕目标：关。面板主页仍然看得到下一步。")])


def main():
    advancements()
    next_fns()
    tips()
    keys()
    priest()
    runtime()
    panel_patch()
    print("guide: %d functions, %d nodes, %d tips, SOFT_LIVE=%s" % (COUNT[0], len(G.NODES), len(G.TIPS), SOFT_LIVE))


if __name__ == "__main__":
    main()
