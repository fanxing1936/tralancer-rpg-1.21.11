# -*- coding: utf-8 -*-
"""路西法终战的文字层：语言文件、双语字幕、配音（做法同序章 prologue_text.py）。

台词：_tools/lufinal_ref/lines.json（从 docs/LUFINAL-SCRIPT.md 导出；L01–L25 配音台词 + U01–U16 界面文字）。
配音：GPT 交付的 takes（_tools/lufinal_ref/vo/takes/<编号>_<n>.ogg），按 vo/picks.json 选，保留母带装进
资源包 assets/rpg/sounds/vo/lufinal/<编号>.ogg，事件 rpg:vo.lufinal.<编号>（类别 voice，衰减 1024）。
字幕：两条粉色 Boss 血条 rpg:lufinal_zh / rpg:lufinal_en（粉色条本身已被资源包藏掉），中文在上、英文在下。

rpg:lufinal/vo/say {id:"L02"}（战斗台词）：每场只播一次音，再叫只出字幕；正在说的时候排队。
rpg:lufinal/sub/<编号>（过场直接调）：换字幕、播音、开始计时。
"""
import io
import json
import os
import shutil
import sys

import prologue_text as PT

HERE = os.path.dirname(os.path.abspath(__file__))
LINES = os.path.join(HERE, "lufinal_ref", "lines.json")
VO_DIR = os.environ.get("LUFINAL_VO_DIR") or os.path.join(HERE, "lufinal_ref", "vo")   # 配音重做期间可临时指向归档
ZH_BAR, EN_BAR = "rpg:lufinal_zh", "rpg:lufinal_en"
AUD = "@a[tag=rpg.luf.aud]"

COLOURS = {"narrator": "#BFB8A8", "lucifer": "#F2E6B8", "michael": "#FFD85A", "antichrist": "#8B1A1A",
           "satan": "#DC4A3E", "eschaton": "#A98BFF"}
WHO = {"narrator": ("", ""), "lucifer": ("路西法", "Lucifer"), "michael": ("米迦勒", "Michael"),
       "antichrist": ("敌基督", "The Antichrist"), "satan": ("撒旦", "Satan"), "eschaton": ("艾斯卡顿", "The Eschaton")}
BODY_ZH, BODY_EN = "#FFFFFF", "#D8D2C4"


def load():
    with io.open(LINES, encoding="utf-8") as fh:
        return json.load(fh)


def picked(lid):
    picks = os.path.join(VO_DIR, "picks.json")
    if not os.path.isfile(picks):
        return None
    take = json.load(io.open(picks, encoding="utf-8")).get(lid)
    p = os.path.join(VO_DIR, "takes", "%s_%s.ogg" % (lid, take)) if take else None
    return p if p and os.path.isfile(p) else None


def seconds(line):
    vo = picked(line["id"])
    if vo:
        return PT.ogg_seconds(vo)
    est = (line.get("est") or "").replace("秒", "").strip()
    try:
        return float(est)
    except ValueError:
        return max(2.0, len(line["en"].split()) / 2.5)


def hold_ticks(line):
    return int(round(seconds(line) * 20)) + 24


def comp(key, fallback, colour, **kw):
    c = {"translate": key, "fallback": fallback, "color": colour, "italic": False}
    c.update(kw)
    return c


def bar_names(line, part=0):
    sp = line["speaker"]
    col = COLOURS[sp]
    zh, en = [], []
    if WHO[sp][0]:
        zh += [comp("rpg.lufinal.who.%s.zh" % sp, "〖%s〗" % WHO[sp][0], col, bold=True)]
        en += [comp("rpg.lufinal.who.%s.en" % sp, WHO[sp][1], col, bold=True), {"text": ": ", "color": col, "bold": True}]
    zh.append(comp("rpg.lufinal.%s.zh" % line["id"], line["zh"], COLOURS["narrator"] if sp == "narrator" else BODY_ZH))
    parts = PT.split_en(line["en"])
    key = "rpg.lufinal.%s.en%s" % (line["id"], "" if part == 0 else "_%d" % (part + 1))
    en.append(comp(key, parts[part], COLOURS["narrator"] if sp == "narrator" else BODY_EN, italic=sp == "narrator"))
    return zh, en


def write_lang(rp, data):
    path = os.path.join(rp, "assets", "rpg", "lang", "en_us.json")
    doc = {}
    if os.path.isfile(path):
        with io.open(path, encoding="utf-8-sig") as fh:
            doc = json.load(fh)
    doc = {k: v for k, v in doc.items() if not k.startswith("rpg.lufinal.")}
    for sp, (zh, en) in WHO.items():
        if zh:
            doc["rpg.lufinal.who.%s.zh" % sp] = "〖%s〗" % zh
            doc["rpg.lufinal.who.%s.en" % sp] = en
    for x in data["lines"]:
        doc["rpg.lufinal.%s.zh" % x["id"]] = x["zh"]
        doc["rpg.lufinal.%s.en_full" % x["id"]] = x["en"]
        for i, part in enumerate(PT.split_en(x["en"])):
            doc["rpg.lufinal.%s.en%s" % (x["id"], "" if i == 0 else "_%d" % (i + 1))] = part
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


def vo_sounds(rp, data):
    out = os.path.join(rp, "assets", "rpg", "sounds", "vo", "lufinal")
    path = os.path.join(rp, "assets", "rpg", "sounds.json")
    sounds = {}
    if os.path.isfile(path):
        with io.open(path, encoding="utf-8-sig") as fh:
            sounds = json.load(fh)
    sounds = {k: v for k, v in sounds.items() if not k.startswith("vo.lufinal.")}
    n = 0
    for x in data["lines"]:
        src = picked(x["id"])
        if not src:
            continue
        os.makedirs(out, exist_ok=True)
        shutil.copyfile(src, os.path.join(out, x["id"].lower() + ".ogg"))
        sounds["vo.lufinal.%s" % x["id"].lower()] = {
            "sounds": [{"name": "rpg:vo/lufinal/%s" % x["id"].lower(), "attenuation_distance": 1024}],
            "subtitle": "rpg.lufinal.%s.en_full" % x["id"]}
        n += 1
    with io.open(path, "w", encoding="utf-8") as fh:
        json.dump(sounds, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    return n


def build_resourcepack(rp, data):
    write_lang(rp, data)
    return vo_sounds(rp, data)


def js(o):
    return json.dumps(o, ensure_ascii=False, separators=(",", ":"))


def build(w, rp, data, P, O):
    """sub/*、vo/say、vo/reset、aud；资源包的语言文件与配音。返回装了几句配音。"""
    n = build_resourcepack(rp, data)
    aud = ["# 谁听得到终战的字幕与配音：坑心 160 格内的玩家，加上正在看过场的人",
           "tag @a remove rpg.luf.aud",
           "execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run tag @a[distance=..160] add rpg.luf.aud",
           "tag @a[tag=rpg.luf.cut] add rpg.luf.aud",
           "execute unless entity @a[tag=rpg.luf.aud,limit=1] at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tag @a[distance=..200] add rpg.luf.aud",
           "bossbar set %s players %s" % (ZH_BAR, AUD), "bossbar set %s players %s" % (EN_BAR, AUD)]
    w("aud", aud)
    tick = ["# 字幕计时（每刻）。英文长句按段在显示时间里依次换；说完了看队列里还有没有下一句",
            "execute unless score #sub %s matches 1.. run return 0" % O,
            "scoreboard players remove #sub %s 1" % O]
    say = ["# 战斗台词（宏 id，如 \"L02\"）：每场只播一次音，再叫只出字幕；正在说就排队",
           "execute if score #cut %s matches 1.. run return 0" % O,
           "$data modify storage %s say set value \"$(id)\"" % P,
           "execute if score #sub %s matches 1.. run return run data modify storage %s q append from storage %s say" % (O, P, P),
           "function %s/vo/pick" % P]
    pick = ["# 按 storage say 分派"]
    stop = ["# 仅停止当前终战台词，保留其他 voice 事件"]
    for x in data["lines"]:
        lid = x["id"]
        code = int(lid[1:])
        total = hold_ticks(x)
        zh, en = bar_names(x)
        body = ["# %s %s：%s" % (lid, x["speaker"], x["zh"]),
                "function %s/aud" % P,
                "bossbar set %s name %s" % (ZH_BAR, js(zh)), "bossbar set %s name %s" % (EN_BAR, js(en)),
                "bossbar set %s visible true" % ZH_BAR, "bossbar set %s visible true" % EN_BAR,
                "scoreboard players set #sub %s %d" % (O, total),
                "scoreboard players set #subn %s %d" % (O, code)]
        if picked(lid):
            body.append("execute as %s at @s run playsound rpg:vo.lufinal.%s voice @s ~ ~ ~ 1 1" % (AUD, lid.lower()))
            stop.append("execute if score #subn %s matches %d run stopsound %s voice rpg:vo.lufinal.%s"
                        % (O, code, AUD, lid.lower()))
        w("sub/%s" % lid.lower(), body)
        w("sub/%s_mute" % lid.lower(), [ln for ln in body if "playsound" not in ln])
        parts = PT.split_en(x["en"])
        for i in range(1, len(parts)):
            at = total - int(total * i / len(parts))
            _, en_i = bar_names(x, i)
            tick.append("execute if score #subn %s matches %d if score #sub %s matches %d run bossbar set %s name %s"
                        % (O, code, O, at, EN_BAR, js(en_i)))
        pick += ["execute if data storage %s {say:\"%s\"} if score #said%s %s matches 1 run return run function %s/sub/%s_mute"
                 % (P, lid, lid, O, P, lid.lower()),
                 "execute if data storage %s {say:\"%s\"} run scoreboard players set #said%s %s 1" % (P, lid, lid, O),
                 "execute if data storage %s {say:\"%s\"} run return run function %s/sub/%s" % (P, lid, P, lid.lower())]
    tick += ["execute if score #sub %s matches 0 if data storage %s q[0] run return run function %s/vo/next" % (O, P, P),
             "execute if score #sub %s matches 0 run bossbar set %s visible false" % (O, ZH_BAR),
             "execute if score #sub %s matches 0 run bossbar set %s visible false" % (O, EN_BAR)]
    w("sub/tick", tick)
    w("sub/clear", stop + ["scoreboard players set #sub %s 0" % O, "scoreboard players set #subn %s 0" % O,
                    "data remove storage %s q" % P,
                    "bossbar set %s visible false" % ZH_BAR, "bossbar set %s visible false" % EN_BAR])
    w("vo/say", say)
    w("vo/pick", pick)
    w("vo/next", ["data modify storage %s say set from storage %s q[0]" % (P, P), "data remove storage %s q[0]" % P,
                  "function %s/vo/pick" % P])
    w("vo/reset", ["# 清空「已播过」记录（每场开场时）"] + ["scoreboard players reset #said%s %s" % (x["id"], O) for x in data["lines"]]
      + ["function %s/sub/clear" % P])
    return n


if __name__ == "__main__":
    print("lufinal voice: %d lines" % build_resourcepack(sys.argv[1], load()))
