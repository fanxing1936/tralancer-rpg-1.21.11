# -*- coding: utf-8 -*-
"""武技 · 格斗模式（策划书「武器武技 · 策划书」Claude Docs Jgv7ovdPqYmBjEdA4cb3BH，用户 2026-12-01「照默认动工」）。

  * 双击 F 进入、Shift+F 退出。进入时除护甲外全部暂存（rpg:arts p<id>），主手 / 副手武器的「本体」存进 storage，
    快捷栏 1–5 放主武器的技能镜像（物品栏里显示技能图标，拿在手里还是武器），第 9 格放主武器本体的镜像（右键用武器原本的主动技），
    6–8 空着；副手放副武器的镜像。镜像带 rpg_art:{sid,k}，退出即作废。
  * 选中 1–5 格再右键放技能（用户 2026-12-02「1-5 任务栏技能使用改成右键使用」），各 3 秒冷却（12-03 从 5 秒改）；1.5 秒内接下一招算连招（每多一招 +15%）；
    12345 / 54321 打出高阶连招（8 秒内置冷却）；出招硬直 0.4 秒，期间的输入缓存一个。
  * F：主副武器互换，放切手技（切入的武器 × 上一招的定位，5 秒冷却）。离地时放空中版本（视线压到向下 35°）。
  * 技能 1 一开始就有，2–5 各花 1 点原质技能点（原质页「武技」）。
  * 招式效果在 arts_moves_*.py，用 arts_core 的原语写。
在 build.sh 里跑在 add_force / add_sephira 之后、prologue_multi 之前（要给序章原树的 iso/save 打补丁，好让四个战场都带上）。
"""
import io
import json
import os
import shutil
import sys

import arts_core as A
from arts_core import O, P, J, t, fn

DP = sys.argv[1] if len(sys.argv) > 1 else "../rpg"
FUNC = os.path.join(DP, "data", "rpg", "function")
A.OUT = os.path.join(FUNC, "arts")
TMP = "@e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1]"
MIRROR = "*[minecraft:custom_data~{rpg_art:{}}]"
NL = chr(10)


def wj(rel, doc):
    path = os.path.join(DP, "data", rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=2)


def read(rel):
    return io.open(os.path.join(FUNC, rel), encoding="utf-8").read()


def write(rel, s):
    io.open(os.path.join(FUNC, rel), "w", encoding="utf-8", newline="\n").write(s)


def patch_top(rel, line):
    s = read(rel)
    if line not in s:
        write(rel, line + "\n" + s)


def ac(c, k):
    return "rpg_ac%d%d" % (c, k)


def au(c):
    return "rpg_au%d" % c


# ============================================================================ 加载、分类
def load():
    objs = ["rpg_art", "rpg_art_sid", "rpg_art_mc", "rpg_art_oc", "rpg_art_fw", "rpg_art_sp", "rpg_art_cls", "rpg_art_cl2",
            "rpg_art_k", "rpg_art_home", "rpg_art_lock", "rpg_art_buf", "rpg_art_win", "rpg_art_cnt", "rpg_art_sq", "rpg_art_sd",
            "rpg_art_lk", "rpg_art_last", "rpg_art_hi", "rpg_art_sw", "rpg_art_rep", "rpg_art_rept", "rpg_art_repi", "rpg_art_repm",
            "rpg_art_rb", "rpg_art_rc", "rpg_art_zl", "rpg_art_zp", "rpg_art_zt", "rpg_art_zm", "rpg_art_zo", "rpg_art_zb",
            "rpg_art_zc", "rpg_art_hn", "rpg_art_ht", "rpg_art_msg", "rpg_art_s1", "rpg_art_s2", "rpg_art_s3", "rpg_art_s4",
            "rpg_art_s5", "rpg_art_s6", "rpg_art_s7", "rpg_art_fl", "rpg_art_fk", "rpg_art_g1", "rpg_art_g2", "rpg_art_g3", "rpg_art_g4", "rpg_art_g5", "rpg_art_ut"]
    objs += [ac(c, k) for c in A.CL for k in range(1, 6)] + [au(c) for c in A.CL]
    lines = ["scoreboard objectives add %s dummy" % o for o in objs]
    lines += ["scoreboard objectives add %s trigger" % A.DO,
              "scoreboard objectives add rpg_art_dead deathCount",
              "scoreboard objectives add rpg_art_left minecraft.custom:minecraft.leave_game",
              "scoreboard players set #100 %s 100" % O, "scoreboard players set #20 %s 20" % O,
              "scoreboard players set #10 %s 10" % O, "scoreboard players set #-1 %s -1" % O]
    names = {}
    for c, key, name, sk, hi, sw, *_ in A.CLASSES:
        for k, s in enumerate(sk, 1):
            names["c%dk%d" % (c, k)] = {"text": "", "extra": [{"text": "[武技]", "color": A.C_TAG, "bold": True, "italic": False},
                                                              {"text": s, "color": "#FFFFFF", "bold": False, "italic": False}]}
    lines.append("data modify storage rpg:arts names set value " + snbt(names))
    fn("load", lines)


def snbt(o):
    """JSON 风格的值 → SNBT（键不加引号，布尔写 1b/0b）"""
    if isinstance(o, bool):
        return "1b" if o else "0b"
    if isinstance(o, dict):
        return "{" + ",".join("%s:%s" % (k, snbt(v)) for k, v in o.items()) + "}"
    if isinstance(o, list):
        return "[" + ",".join(snbt(v) for v in o) + "]"
    if isinstance(o, str):
        return json.dumps(o, ensure_ascii=False)
    return str(o)


def classify():
    """#m / #o = 主手 / 副手武器的类别（0 不是武器）。短刀先认（小刀、镰刀、珊瑚刃、弯刀等模型，或冶炼出的短刀）。"""
    dag = ['*[minecraft:custom_data~{rpg_class:"dagger"}]'] + [
        "minecraft:netherite_axe[minecraft:custom_model_data={floats:[%d.0f]}]" % n for n in (1110001, 1110002, 1110003, 1110005, 1110006)] + [
        "minecraft:netherite_sword[minecraft:custom_model_data={floats:[%d.0f]}]" % n for n in (1110008, 1110009)]
    spear_alt = ["minecraft:mace[minecraft:custom_model_data={floats:[%d.0f]}]" % n for n in (1110001, 1110005)]
    for hand, var in (("mainhand", "#m"), ("offhand", "#o")):
        L = ["scoreboard players set %s %s 0" % (var, O)]
        rules = ([(2, d) for d in dag] + [(5, s) for s in spear_alt] +
                 [(1, "#minecraft:swords"), (3, "#minecraft:axes"), (4, "minecraft:mace"), (5, "#minecraft:spears"),
                  (6, "minecraft:bow"), (7, "minecraft:crossbow")])
        for c, pred in rules:
            L.append("execute if score %s %s matches 0 if items entity @s weapon.%s %s run scoreboard players set %s %s %d"
                     % (var, O, hand, pred, var, O, c))
        fn("cls/" + hand, L)


# ============================================================================ 每刻
def tick():
    fn("tick", [
        "execute store result score #now %s run time query gametime" % O,
        "scoreboard players operation #t4 %s = #now %s" % (O, O),
        "scoreboard players set #4 %s 4" % O,
        "scoreboard players operation #t4 %s %%= #4 %s" % (O, O),
        "scoreboard players operation #t20 %s = #now %s" % (O, O),
        "scoreboard players operation #t20 %s %%= #20 %s" % (O, O),
        "scoreboard players operation #t10 %s = #now %s" % (O, O),
        "scoreboard players operation #t10 %s %%= #10 %s" % (O, O),
        "execute as @a at @s run function %s/player" % P,
        "execute if score #zones %s matches 1 run function %s/zones" % (O, P),
        "execute as @e[type=minecraft:text_display,tag=rpg.art.fx] at @s run function %s/fx/tick" % P,
        "execute as @e[type=minecraft:item_display,tag=rpg.art.fx] at @s run function %s/fx/tick" % P,
        "execute if score #t4 %s matches 0 as @e[type=minecraft:item] if items entity @s contents %s run kill @s" % (O, MIRROR),
        "execute as @a[scores={%s=1..}] at @s run function %s/press" % (A.DO, P),
        "execute if score #t20 %s matches 0 run scoreboard players enable @a %s" % (O, A.DO),
        "execute if score #t20 %s matches 0 run tag @e[tag=rpg.art.stun] remove rpg.art.stun" % O,
        "execute if score #t20 %s matches 0 run function %s/sweeps" % (O, P),
    ])
    fn("player", [
        "execute if score #t20 %s matches 0 run function %s/purge" % (O, P),
        "execute if entity @s[tag=rpg.art.on] run return run function %s/on/tick" % P,
        "scoreboard players set @s rpg_art_dead 0",
        "scoreboard players set @s rpg_art_left 0",
        "function %s/off/tick" % P,
    ])
    # ---------------------------------------------------------------- 模式外：双击 F
    fn("off/tick", [
        "execute if score @s rpg_art_sp matches 1.. if score @s rpg_art_sp <= #now %s run function %s/stonecast" % (O, P),
        "function %s/cls/mainhand" % P,
        "function %s/cls/offhand" % P,
        "execute if score #m %s matches 0 if score #o %s matches 0 run return run function %s/off/none" % (O, O, P),
        "# 上一刻主手 / 副手的类别这一刻对调了 = 按了 F",
        "execute if score #o %s = @s rpg_art_mc if score #m %s = @s rpg_art_oc unless score #m %s = #o %s run function %s/fpress" % (O, O, O, O, P),
        "scoreboard players operation @s rpg_art_mc = #m %s" % O,
        "scoreboard players operation @s rpg_art_oc = #o %s" % O,
    ])
    fn("off/none", ["scoreboard players set @s rpg_art_mc 0", "scoreboard players set @s rpg_art_oc 0"])
    fn("fpress", [
        "execute if score @s rpg_art_fw >= #now %s run return run function %s/fdouble" % (O, P),
        "scoreboard players operation @s rpg_art_fw = #now %s" % O,
        "scoreboard players add @s rpg_art_fw 6",
    ])
    fn("fdouble", ["scoreboard players set @s rpg_art_fw 0", "scoreboard players set @s rpg_art_sp 0", "function %s/enter" % P])
    fn("fstone", [
        "# 锻造符石的 F（rpg:forge/stone/swap 换回来之后调用）：先不放，等 0.3 秒看是不是双击",
        "execute store result score #now %s run time query gametime" % O,
        "execute if score @s rpg_art_fw >= #now %s run return run function %s/fdouble" % (O, P),
        "scoreboard players operation @s rpg_art_fw = #now %s" % O,
        "scoreboard players add @s rpg_art_fw 6",
        "scoreboard players operation @s rpg_art_sp = #now %s" % O,
        "scoreboard players add @s rpg_art_sp 7",
    ])
    fn("stonecast", ["scoreboard players set @s rpg_art_sp 0", "function rpg:forge/stone/try"])

    # ---------------------------------------------------------------- 模式中
    k_lines = ["scoreboard players set #k %s 0" % O] + [
        "execute if items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:%d}}] run scoreboard players set #k %s %d" % (k, O, k)
        for k in (1, 2, 3, 4, 5, 9)]
    fn("on/tick", [
        "execute if score @s rpg_art_dead matches 1.. run return run function %s/exit" % P,
        "execute if score @s rpg_art_left matches 1.. run return run function %s/exit" % P,
        "execute if entity @s[tag=rpg.ob] run return run function %s/exit" % P,
        "execute if entity @s[tag=rpg.dt.me] run return run function %s/exit" % P,
        "execute if entity @s[gamemode=spectator] run return run function %s/exit" % P,
        "# F：副手里出现了主武器的镜像",
        "execute if items entity @s weapon.offhand %s unless items entity @s weapon.offhand *[minecraft:custom_data~{rpg_art:{k:0}}] run return run function %s/swap/event" % (MIRROR, P),
        "# 空手（第 6–9 格）按 F：副武器到了主手",
        "execute if items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{o:1b}}] run return run function %s/swap/event" % P,
        "# 战斗模式下不能拾取掉落物（用户 2026-12-01）：身边的掉落物一直保持拾取冷却",
        "execute as @e[type=minecraft:item,distance=..4] run data modify entity @s PickupDelay set value 10s",
    ] + k_lines + [
        "execute if score #k %s matches 0 run function %s/empty" % (O, P),
        "execute if score #k %s matches 1.. unless score #k %s = @s rpg_art_k run function %s/sel" % (O, O, P),
        "execute if score @s rpg_art_buf matches 1.. if score @s rpg_art_lock <= #now %s run function %s/buf" % (O, P),
        "execute if score @s rpg_art_rep matches 1.. if score @s rpg_art_rept <= #now %s run function %s/rep/step" % (O, P),
        "function %s/glint/check" % P,
        "execute if score #t10 %s matches 0 run function %s/sync" % (O, P),
    ])
    fn("empty", [
        "# 手里没有镜像：第 6–8 格是空的（用户 2026-12-01「后面那几个栏空着就行」）；第 1–5、9 格空了就补",
        "execute if score @s rpg_art_k matches 0 run return 0",
        "execute store result score #sl %s run data get entity @s SelectedItemSlot" % O,
        "execute if score #sl %s matches 0..4 run return run function %s/mirror/all" % (O, P),
        "execute if score #sl %s matches 8 run return run function %s/mirror/all" % (O, P),
        "scoreboard players set @s rpg_art_k 0",
    ])
    fn("sel", [
        "scoreboard players operation @s rpg_art_k = #k %s" % O,
        "function %s/mirror/one" % P,
    ])
    # 右键放技能（用户 2026-12-02）：技能镜像带 consumable（近战）/ 换成无原生用法的底材（弓弩），按下右键 using_item 就响。
    # 按住期间每刻都响：只认按下的那一刻（和圣徽 rpg:force/use 同一写法）。第 9 格不归这里管，是武器本体自己的主动技。
    fn("use", [
        "advancement revoke @s only rpg:arts/use",
        "execute unless entity @s[tag=rpg.art.on] run return 0",
        "execute store result score #now %s run time query gametime" % O,
        "scoreboard players operation #g %s = #now %s" % (O, O),
        "scoreboard players remove #g %s 1" % O,
        "execute if score @s rpg_art_ut >= #g %s run return run scoreboard players operation @s rpg_art_ut = #now %s" % (O, O),
        "scoreboard players operation @s rpg_art_ut = #now %s" % O,
    ] + k_lines[:6] + [
        "execute if score #k %s matches 1..5 run function %s/req" % (O, P),
    ])
    fn("req", [
        "execute if score @s rpg_art_lock > #now %s run return run scoreboard players operation @s rpg_art_buf = #k %s" % (O, O),
        "function %s/cast" % P,
    ])
    fn("buf", ["scoreboard players operation #k %s = @s rpg_art_buf" % O, "scoreboard players set @s rpg_art_buf 0",
               "function %s/cast" % P])
    # 持续多段
    rs = ["scoreboard players operation #base %s = @s rpg_art_rb" % O, "scoreboard players operation #cb %s = @s rpg_art_rc" % O,
          "tag @s add rpg.art.me"]
    rs += ["execute if score @s rpg_art_repm matches %d run function %s/rep/%d" % (rid, P, rid) for rid, _k, _i in A.REP]
    rs += ["tag @s remove rpg.art.me", "scoreboard players remove @s rpg_art_rep 1",
           "scoreboard players operation @s rpg_art_rept += @s rpg_art_repi"]
    fn("rep/step", rs)
    # 持续区域
    fn("zones", ["scoreboard players set #zones %s 0" % O,
                 "execute as @e[type=minecraft:marker,tag=rpg.art.zone] at @s run function %s/zone" % P])
    fn("zone", ["scoreboard players set #zones %s 1" % O,
                "scoreboard players remove @s rpg_art_zl 1",
                "scoreboard players add @s rpg_art_zt 1",
                "execute if score @s rpg_art_zt >= @s rpg_art_zp run function %s/zone_fire" % P,
                "execute if score @s rpg_art_zl matches ..0 run kill @s"])
    zf = ["scoreboard players set @s rpg_art_zt 0",
          "scoreboard players operation #base %s = @s rpg_art_zb" % O,
          "scoreboard players operation #cb %s = @s rpg_art_zc" % O,
          "scoreboard players operation #zo %s = @s rpg_art_zo" % O,
          "execute as @a if score @s rpg_fg_id = #zo %s run tag @s add rpg.art.me" % O]
    zf += ["execute if score @s rpg_art_zm matches %d run function %s/z/%d" % (zid, P, zid) for zid, _k in A.ZONES]
    zf += ["tag @a[tag=rpg.art.me] remove rpg.art.me"]
    fn("zone_fire", zf)


# ============================================================================ 进出与镜像
def enter_exit():
    clear = ["item replace entity @s container.%d with minecraft:air" % i for i in range(36)] + [
        "item replace entity @s weapon.offhand with minecraft:air"]
    fn("enter", [
        "# 进入格斗模式（as/at 玩家）：主手得是武器",
        "execute if entity @s[tag=rpg.art.on] run return 0",
        "execute if entity @s[tag=rpg.ob] run return 0",
        "execute if entity @s[tag=rpg.dt.me] run return run function %s/say {m:\"达阿特试炼里不能进格斗模式\"}" % P,
        "execute if entity @s[gamemode=spectator] run return 0",
        "function %s/cls/mainhand" % P,
        "function %s/cls/offhand" % P,
        "execute if score #m %s matches 0 run return run function %s/say {m:\"主手要拿着武器\"}" % (O, P),
        "execute unless score @s rpg_fg_id matches 1.. run function rpg:forge/new_id",
        'summon minecraft:item_display ~ ~ ~ {Tags:["rpg.art.tmp"],view_range:0f}',
        "execute unless entity %s run return 0" % TMP,
        "execute store result score @s rpg_art_home run data get entity @s SelectedItemSlot",
        "execute store result storage rpg:arts tmp.id int 1 run scoreboard players get @s rpg_fg_id",
        "execute store result storage rpg:arts tmp.sel int 1 run scoreboard players get @s rpg_art_home",
        "function %s/enter_m with storage rpg:arts tmp" % P,
        "kill %s" % TMP,
        "scoreboard players add #sid %s 1" % O,
        "scoreboard players operation @s rpg_art_sid = #sid %s" % O,
        "scoreboard players operation @s rpg_art_cls = #m %s" % O,
        "scoreboard players operation @s rpg_art_cl2 = #o %s" % O,
    ] + clear + [
        "tag @s add rpg.art.on",
        "scoreboard players operation @s rpg_art_k = @s rpg_art_home",
        "scoreboard players add @s rpg_art_k 1",
        "execute if score @s rpg_art_k matches 6.. run scoreboard players set @s rpg_art_k 0",
        "scoreboard players set @s rpg_art_buf 0",
        "scoreboard players set @s rpg_art_rep 0",
        "scoreboard players set @s rpg_art_cnt 0",
        "scoreboard players set @s rpg_art_sq 0",
        "scoreboard players set @s rpg_art_sd 0",
        "scoreboard players set @s rpg_art_last 0",
        "scoreboard players set @s rpg_art_lk 0",
        "scoreboard players set @s rpg_art_win 0",
        "scoreboard players add @s rpg_art_hi 0",
        "scoreboard players add @s rpg_art_sw 0",
        "scoreboard players add @s rpg_art_ht 0",
        "scoreboard players set @s rpg_art_dead 0",
        "scoreboard players set @s rpg_art_left 0",
        "function %s/mirror/all" % P,
        A.sound("minecraft:item.armor.equip_netherite", 1.0, 0.8),
        A.sound("minecraft:block.anvil.land", 0.4, 1.6),
        "particle minecraft:crit ~ ~1 ~ 0.4 0.6 0.4 0.2 20",
        "function %s/say {m:\"进入格斗模式：选 1–5 格右键放技能，第 9 格右键用武器主动技，F 换手，Shift+F 退出\"}" % P,
    ])
    fn("enter_m", [
        "$data remove storage rpg:arts p$(id)",
        "$data modify storage rpg:arts p$(id).main set from entity @s SelectedItem",
        "$data modify storage rpg:arts p$(id).inv set from entity @s Inventory",
        "$data remove storage rpg:arts p$(id).inv[{Slot:$(sel)b}]",
        "$execute if score #o %s matches 1.. run data modify storage rpg:arts p$(id).off set from entity @s equipment.offhand" % O,
        "$execute if score #o %s matches 0 if items entity @s weapon.offhand * run data modify storage rpg:arts p$(id).offx set from entity @s equipment.offhand" % O,
    ])
    fn("exit", [
        "# 退出格斗模式（as/at 玩家）：本体放回原位，暂存的东西全部还回去",
        "function %s/sync" % P,
        "# 模式里从箱子拿进背包的东西（不是镜像）先丢在脚下，免得被下面清格子清掉",
    ] + ["execute if items entity @s container.%d * unless items entity @s container.%d %s run function %s/drop {n:%d}" % (i, i, MIRROR, P, i)
         for i in range(36)] + [
        'summon minecraft:item_display ~ ~ ~ {Tags:["rpg.art.tmp"],view_range:0f}',
        "execute unless entity %s run return 0" % TMP,
    ] + clear + [
        "execute store result storage rpg:arts tmp.id int 1 run scoreboard players get @s rpg_fg_id",
        "execute store result storage rpg:arts tmp.home int 1 run scoreboard players get @s rpg_art_home",
        "function %s/exit_m with storage rpg:arts tmp" % P,
        "kill %s" % TMP,
        "tag @s remove rpg.art.on",
        "scoreboard players set @s rpg_art_sid 0",
        "scoreboard players set @s rpg_art_dead 0",
        "scoreboard players set @s rpg_art_left 0",
        "scoreboard players set @s rpg_art_rep 0",
        "scoreboard players set @s rpg_art_mc 0",
        "scoreboard players set @s rpg_art_oc 0",
        A.sound("minecraft:item.armor.equip_leather", 1.0, 0.9),
        "function %s/say {m:\"退出格斗模式\"}" % P,
    ])
    fn("exit_m", [
        "$data modify storage rpg:arts r set from storage rpg:arts p$(id).inv",
        "function %s/rest/loop" % P,
        "item replace entity %s contents with minecraft:air" % TMP,
        "$execute if data storage rpg:arts p$(id).main run data modify entity %s item set from storage rpg:arts p$(id).main" % TMP,
        "$execute if data storage rpg:arts p$(id).main run item replace entity @s container.$(home) from entity %s contents" % TMP,
        "item replace entity %s contents with minecraft:air" % TMP,
        "$execute if data storage rpg:arts p$(id).off run data modify entity %s item set from storage rpg:arts p$(id).off" % TMP,
        "$execute if data storage rpg:arts p$(id).off run item replace entity @s weapon.offhand from entity %s contents" % TMP,
        "item replace entity %s contents with minecraft:air" % TMP,
        "$execute if data storage rpg:arts p$(id).offx run data modify entity %s item set from storage rpg:arts p$(id).offx" % TMP,
        "$execute if data storage rpg:arts p$(id).offx run item replace entity @s weapon.offhand from entity %s contents" % TMP,
        "$data remove storage rpg:arts p$(id)",
    ])
    fn("rest/loop", [
        "execute unless data storage rpg:arts r[0] run return 0",
        "execute store result storage rpg:arts rs.s int 1 run data get storage rpg:arts r[0].Slot",
        "data remove storage rpg:arts r[0].Slot",
        "item replace entity %s contents with minecraft:air" % TMP,
        "data modify entity %s item set from storage rpg:arts r[0]" % TMP,
        "function %s/rest/put with storage rpg:arts rs" % P,
        "data remove storage rpg:arts r[0]",
        "function %s/rest/loop" % P,
    ])
    fn("rest/put", ["$item replace entity @s container.$(s) from entity %s contents" % TMP])
    fn("drop", ['summon minecraft:item ~ ~0.5 ~ {Item:{id:"minecraft:stone",count:1},PickupDelay:20s,Tags:["rpg.art.drop"]}',
                "$item replace entity @e[type=minecraft:item,tag=rpg.art.drop,distance=..2,limit=1] contents from entity @s container.$(n)",
                "item replace entity @s container.$(n) with minecraft:air".replace("item replace", "$item replace"),
                "tag @e[type=minecraft:item,tag=rpg.art.drop] remove rpg.art.drop"])
    fn("exit_if", ["execute if entity @s[tag=rpg.art.on] run function %s/exit" % P])
    fn("dim", ["advancement revoke @s only rpg:arts/dim", "function %s/exit_if" % P])

    # 镜像
    comp = "item.components.\"minecraft:%s\""
    use_c = "{consume_seconds:100000f,animation:\"none\",sound:\"minecraft:intentionally_empty\",has_consume_particles:0b}"

    def build(k):
        L = ["$data modify entity %s item set from storage rpg:arts p$(id).main" % TMP,
             "$data modify entity %s %s.rpg_art set value {sid:$(sid),k:%d}" % (TMP, comp % "custom_data", k)]
        if k <= 5:
            L += [
                "$data modify entity %s %s set from storage rpg:arts names.c$(c)k%d" % (TMP, comp % "custom_name", k),
                "# 物品栏里显示技能图标（资源包 add_arts_icons：武器的物品模型在 gui 里按这串字选图标，手持照旧）",
                "$data modify entity %s %s.strings set value [\"arts_c$(c)k%d\"]" % (TMP, comp % "custom_model_data", k),
                "# 右键：近战（剑 / 短刀 / 斧 / 锤）加一个吃不完的 consumable；长枪本身能右键蓄力",
                "execute if score @s rpg_art_cls matches 1..4 run data modify entity %s %s set value %s" % (TMP, comp % "consumable", use_c),
                "execute if score @s rpg_art_cls matches 5 unless items entity %s contents #minecraft:spears run data modify entity %s %s set value %s" % (TMP, TMP, comp % "consumable", use_c),
                "# 弓弩的技能格换成没有原生用法的底材（不然右键会真的拉弓 / 射出装好的箭），外观照旧",
                "execute if score @s rpg_art_cls matches 6..7 run data modify entity %s item.id set value \"minecraft:stick\"" % TMP,
                "execute if score @s rpg_art_cls matches 6 unless data entity %s %s run data modify entity %s %s set value \"minecraft:bow\"" % (TMP, comp % "item_model", TMP, comp % "item_model"),
                "execute if score @s rpg_art_cls matches 7 unless data entity %s %s run data modify entity %s %s set value \"minecraft:crossbow\"" % (TMP, comp % "item_model", TMP, comp % "item_model"),
                "execute if score @s rpg_art_cls matches 6..7 run data modify entity %s %s set value 1" % (TMP, comp % "max_stack_size"),
                "execute if score @s rpg_art_cls matches 6..7 run data modify entity %s %s set value %s" % (TMP, comp % "consumable", use_c),
            ]
        L.append("item replace entity @s hotbar.%d from entity %s contents" % (k - 1, TMP))
        return L
    head = ["execute store result storage rpg:arts tmp.id int 1 run scoreboard players get @s rpg_fg_id",
            "execute store result storage rpg:arts tmp.sid int 1 run scoreboard players get @s rpg_art_sid",
            "execute store result storage rpg:arts tmp.c int 1 run scoreboard players get @s rpg_art_cls",
            'summon minecraft:item_display ~ ~ ~ {Tags:["rpg.art.tmp"],view_range:0f}',
            "execute unless entity %s run return 0" % TMP]
    fn("mirror/all", head + ["function %s/mirror/all_m with storage rpg:arts tmp" % P, "kill %s" % TMP,
                             "function %s/glint/refresh" % P])
    allm = []
    for k in (1, 2, 3, 4, 5, 9):
        allm += build(k)
    allm += ["execute if items entity @s hotbar.%d %s run item replace entity @s hotbar.%d with minecraft:air" % (n, MIRROR, n) for n in range(5, 8)]
    allm += ["$execute if score @s rpg_art_cl2 matches 1.. run data modify entity %s item set from storage rpg:arts p$(id).off" % TMP,
             "$execute if score @s rpg_art_cl2 matches 1.. run data modify entity %s item.components.\"minecraft:custom_data\".rpg_art set value {sid:$(sid),k:0,o:1b}" % TMP,
             "execute if score @s rpg_art_cl2 matches 1.. run item replace entity @s weapon.offhand from entity %s contents" % TMP,
             "execute unless score @s rpg_art_cl2 matches 1.. run item replace entity @s weapon.offhand with minecraft:air"]
    fn("mirror/all_m", allm)
    fn("mirror/one", head + ["function %s/mirror/one_m with storage rpg:arts tmp" % P, "kill %s" % TMP,
                             "function %s/glint/refresh" % P])
    one = []
    for k in (1, 2, 3, 4, 5, 9):
        for l in build(k):
            if l.startswith("#"):
                continue
            if l.startswith("$data"):
                one.append(l.replace("$data", "$execute if score #k %s matches %d run data" % (O, k), 1))
            elif l.startswith("execute "):
                one.append(l.replace("execute ", "execute if score #k %s matches %d " % (O, k), 1))
            else:
                one.append(l.replace("item replace", "execute if score #k %s matches %d run item replace" % (O, k), 1))
    fn("mirror/one_m", one)
    fn("sync", ["execute unless items entity @s weapon.mainhand %s run return 0" % MIRROR,
                "execute store result storage rpg:arts tmp.id int 1 run scoreboard players get @s rpg_fg_id",
                "function %s/sync_m with storage rpg:arts tmp" % P])
    fn("sync_m", [
        "$execute if data entity @s SelectedItem.components.\"minecraft:damage\" run data modify storage rpg:arts p$(id).main.components.\"minecraft:damage\" set from entity @s SelectedItem.components.\"minecraft:damage\"",
        "$execute if data entity @s SelectedItem.components.\"minecraft:custom_data\".rpg_eq run data modify storage rpg:arts p$(id).main.components.\"minecraft:custom_data\".rpg_eq set from entity @s SelectedItem.components.\"minecraft:custom_data\".rpg_eq",
    ])
    # 冷却光泽：就绪的技能格发光，冷却中不发光
    ref, chk = [], []
    for c in A.CL:
        for k in range(1, 6):
            ref += ["execute if score @s rpg_art_cls matches %d if score @s %s > #now %s run scoreboard players set @s rpg_art_g%d 0" % (c, ac(c, k), O, k),
                    "execute if score @s rpg_art_cls matches %d unless score @s %s > #now %s run scoreboard players set @s rpg_art_g%d 1" % (c, ac(c, k), O, k)]
            chk.append("execute if score @s rpg_art_cls matches %d if score @s rpg_art_g%d matches 0 unless score @s %s > #now %s run function %s/glint/on%d"
                       % (c, k, ac(c, k), O, P, k))
    for k in range(1, 6):
        ref += ["execute if score @s rpg_art_g%d matches 1 run item modify entity @s hotbar.%d rpg:arts/glint_on" % (k, k - 1),
                "execute if score @s rpg_art_g%d matches 0 run item modify entity @s hotbar.%d rpg:arts/glint_off" % (k, k - 1)]
        fn("glint/on%d" % k, ["scoreboard players set @s rpg_art_g%d 1" % k,
                              "item modify entity @s hotbar.%d rpg:arts/glint_on" % (k - 1),
                              A.sound("minecraft:block.note_block.hat", 0.3, 1.8).replace("@a[distance=..16]", "@s")])
    fn("glint/refresh", ["scoreboard players add @s %s 0" % ac(c, k) for c in A.CL for k in range(1, 6)] + ref)
    fn("glint/check", chk)
    wj("rpg/item_modifier/arts/glint_on.json", {"function": "minecraft:set_components",
                                                 "components": {"minecraft:enchantment_glint_override": True}})
    wj("rpg/item_modifier/arts/glint_off.json", {"function": "minecraft:set_components",
                                                  "components": {"minecraft:enchantment_glint_override": False}})

    # 清理：作废的镜像
    fn("purge", [
        "execute if entity @s[tag=!rpg.art.on] if items entity @s container.* %s run clear @s %s" % (MIRROR, MIRROR),
        "execute if entity @s[tag=!rpg.art.on] if items entity @s weapon.offhand %s run item replace entity @s weapon.offhand with minecraft:air" % MIRROR,
        "execute if entity @s[tag=rpg.art.on] if items entity @s inventory.* %s run function %s/purge_inv" % (MIRROR, P),
        "execute if entity @s[tag=rpg.art.on] run function %s/purge_sid_go" % P,
    ])
    fn("purge_inv", ["clear @s %s" % MIRROR, "function %s/mirror/all" % P])
    fn("purge_sid_go", ["execute store result storage rpg:arts tmp.sid int 1 run scoreboard players get @s rpg_art_sid",
                        "function %s/purge_sid with storage rpg:arts tmp" % P])
    fn("purge_sid", [
        "$execute store result score #n %s run clear @s *[minecraft:custom_data~{rpg_art:{}},!minecraft:custom_data~{rpg_art:{sid:$(sid)}}]" % O,
        "execute if score #n %s matches 1.. run function %s/mirror/all" % (O, P)])

    # 换手
    fn("swap/event", [
        "execute if predicate rpg:forge/sneaking run return run function %s/exit" % P,
        "execute unless score @s rpg_art_cl2 matches 1.. run return run function %s/mirror/all" % P,
        "function %s/sync" % P,
        "execute store result storage rpg:arts tmp.id int 1 run scoreboard players get @s rpg_fg_id",
        "function %s/swap/m with storage rpg:arts tmp" % P,
        "scoreboard players operation #t %s = @s rpg_art_cls" % O,
        "scoreboard players operation @s rpg_art_cls = @s rpg_art_cl2",
        "scoreboard players operation @s rpg_art_cl2 = #t %s" % O,
        "scoreboard players set @s rpg_art_sq 0",
        "scoreboard players set @s rpg_art_sd 0",
        "function %s/mirror/all" % P,
        A.sound("minecraft:item.armor.equip_iron", 0.8, 1.3),
        "execute if score @s rpg_art_sw > #now %s run return 0" % O,
        "scoreboard players operation @s rpg_art_sw = #now %s" % O,
        "scoreboard players add @s rpg_art_sw %d" % A.SWAP_CD,
        "scoreboard players operation #role %s = @s rpg_art_last" % O,
        "execute unless score #role %s matches 1..5 run scoreboard players set #role %s 1" % (O, O),
        "function %s/pre" % P,
        "execute if score @s rpg_art_cls matches 1..5 run function %s/lunge" % P,
        "function %s/swap/do" % P,
        "scoreboard players set @s rpg_art_hn 3",
        "scoreboard players operation @s rpg_art_ht = #now %s" % O,
        "scoreboard players add @s rpg_art_ht 30",
        "function %s/post" % P,
    ])
    fn("swap/m", [
        "$data modify storage rpg:arts p$(id).t set from storage rpg:arts p$(id).main",
        "$data modify storage rpg:arts p$(id).main set from storage rpg:arts p$(id).off",
        "$data modify storage rpg:arts p$(id).off set from storage rpg:arts p$(id).t",
        "$data remove storage rpg:arts p$(id).t",
    ])
    sd = []
    for c in A.CL:
        for r in range(1, 6):
            sd.append("execute if score @s rpg_art_cls matches %d if score #role %s matches %d run return run function %s/c/%d/sw%d"
                      % (c, O, r, P, c, r))
    fn("swap/do", sd)


# ============================================================================ 施放
def cast():
    disp = []
    for c in A.CL:
        for k in range(1, 6):
            disp.append("execute if score @s rpg_art_cls matches %d if score #k %s matches %d run return run function %s/c/%d/%d/try" % (c, O, k, P, c, k))
    fn("cast", disp)
    for c, key, name, sk, hi, sw, *_ in A.CLASSES:
        for k in range(1, 6):
            L = ["# %s · %s（as/at 玩家）" % (name, sk[k - 1])]
            if k > 1:
                L.append("execute unless score @s %s matches %d.. run return run function %s/say {m:\"「%s」还没解锁：原质页 →「武技」花 1 点技能点\"}"
                         % (au(c), k - 1, P, sk[k - 1]))
            L += [
                "execute if score @s %s > #now %s run return run function %s/cooling" % (ac(c, k), O, P),
                "scoreboard players operation @s %s = #now %s" % (ac(c, k), O),
                "scoreboard players add @s %s %d" % (ac(c, k), A.COOLDOWN),
                "scoreboard players set @s rpg_art_g%d 0" % k,
                "item modify entity @s hotbar.%d rpg:arts/glint_off" % (k - 1),
                "scoreboard players set #k %s %d" % (O, k),
                "function %s/combo" % P,
                "scoreboard players operation @s rpg_art_lock = #now %s" % O,
                "scoreboard players add @s rpg_art_lock %d" % A.LOCK,
                "scoreboard players set @s rpg_art_last %d" % k,
                "function %s/pre" % P,
            ] + (["execute if score @s rpg_art_cls matches 1..5 run function %s/lunge" % P] if k > 1 else []) + [
                "execute if score #air %s matches 1 rotated ~ 35 run function %s/c/%d/%d/do" % (O, P, c, k),
                "execute unless score #air %s matches 1 run function %s/c/%d/%d/do" % (O, P, c, k),
            ] + (["function %s/rune" % P] if k == 4 else []) + [
                "execute if score #hi %s matches 1 run function %s/c/%d/hi1" % (O, P, c),
                "execute if score #hi %s matches 2 run function %s/c/%d/hi2" % (O, P, c),
                "function %s/post" % P,
            ]
            fn("c/%d/%d/try" % (c, k), L)
    fn("cooling", ["execute if score @s rpg_art_msg > #now %s run return 0" % O,
                   "scoreboard players operation @s rpg_art_msg = #now %s" % O,
                   "scoreboard players add @s rpg_art_msg 6",
                   "playsound minecraft:block.dispenser.fail player @s ~ ~ ~ 0.4 1.6"])
    fn("say", ["$tellraw @s " + J(["", t("[武技] ", A.C_TAG, True), t("$(m)", A.C_BODY)])])
    # 连招与高阶判定（#k = 这一招）
    fn("combo", [
        "scoreboard players set #hi %s 0" % O,
        "execute if score @s rpg_art_win >= #now %s run scoreboard players add @s rpg_art_cnt 1" % O,
        "execute unless score @s rpg_art_win >= #now %s run scoreboard players set @s rpg_art_cnt 1" % O,
        "scoreboard players operation @s rpg_art_win = #now %s" % O,
        "scoreboard players add @s rpg_art_win %d" % A.WINDOW,
        "# 连击加成",
        "scoreboard players operation #cb %s = @s rpg_art_cnt" % O,
        "scoreboard players remove #cb %s 1" % O,
        "scoreboard players set #m %s %d" % (O, A.COMBO_STEP),
        "scoreboard players operation #cb %s *= #m %s" % (O, O),
        "execute if score #cb %s matches %d.. run scoreboard players set #cb %s %d" % (O, A.COMBO_CAP, O, A.COMBO_CAP),
        "# 顺序：相邻两招差 ±1 且方向不变就往下数，数满 5 = 高阶",
        "scoreboard players operation #d %s = #k %s" % (O, O),
        "scoreboard players operation #d %s -= @s rpg_art_lk" % O,
        "function %s/seq" % P,
        "scoreboard players operation @s rpg_art_lk = #k %s" % O,
        "execute if score @s rpg_art_sq matches 5.. run function %s/seq/done" % P,
        "# 连击用标题打在屏幕中间（用户 2026-12-02「连击直接用标题展现出来，增加打击感」）",
        "execute if score #hi %s matches 1.. run return run function %s/ctitle/hi" % (O, P),
        "execute if score @s rpg_art_cnt matches 2.. run function %s/ctitle/n" % P,
    ])
    # 连击标题：瞬间弹出、停 0.7 秒、0.3 秒淡出；数字越连越烫（亮金 → 金 → 橙 → 红），音高跟着往上走
    heat = [(2, "#FFF2A8", 0.9), (3, "#FFD85A", 1.05), (4, "#FFA040", 1.2), (5, "#FF5A3C", 1.35)]
    ct = ["title @s times 0 14 6",
          "title @s subtitle %s" % J(["", {"text": "伤害 +", "color": A.C_MUTED, "bold": False, "italic": False},
                                       {"score": {"name": "#cb", "objective": O}, "color": A.C_BODY, "bold": True, "italic": False},
                                       {"text": "%", "color": A.C_BODY, "bold": True, "italic": False}])]
    for n, col, pitch in heat:
        rng = "%d" % n if n < 5 else "%d.." % n
        ct += ["execute if score @s rpg_art_cnt matches %s run title @s title %s" % (rng, J(["", {"score": {"name": "@s", "objective": "rpg_art_cnt"}, "color": col, "bold": True, "italic": False},
                                                                                         {"text": " 连击", "color": col, "bold": True, "italic": False}])),
               "execute if score @s rpg_art_cnt matches %s run playsound minecraft:entity.player.attack.strong player @s ~ ~ ~ 0.7 %.2f" % (rng, pitch)]
    fn("ctitle/n", ct)
    hi = ["title @s times 0 26 10"]
    for c, key, name, sk, hname, *_ in A.CLASSES:
        for w in (1, 2):
            hi += ["execute if score #hi %s matches %d if score @s rpg_art_cls matches %d run title @s subtitle %s"
                   % (O, w, c, J(["", {"text": "高阶连招 · %s · " % ("正序" if w == 1 else "逆序"), "color": A.C_TAG, "bold": True, "italic": False},
                                   {"score": {"name": "@s", "objective": "rpg_art_cnt"}, "color": "#FFD85A", "bold": True, "italic": False},
                                   {"text": " 连击", "color": "#FFD85A", "bold": True, "italic": False}])),
                   "execute if score #hi %s matches %d if score @s rpg_art_cls matches %d run title @s title %s"
                   % (O, w, c, J(["", {"text": hname[w - 1], "color": "#FFD85A", "bold": True, "italic": False}]))]
    hi += ["playsound minecraft:entity.player.attack.knockback player @s ~ ~ ~ 1 0.7",
           "playsound minecraft:block.bell.use player @s ~ ~ ~ 0.6 1.6"]
    fn("ctitle/hi", hi)
    fn("seq", [
        "execute if score @s rpg_art_cnt matches 1 run return run function %s/seq/one" % P,
        "execute if score @s rpg_art_sd matches 0 run return run function %s/seq/fresh" % P,
        "execute if score #d %s = @s rpg_art_sd run return run scoreboard players add @s rpg_art_sq 1" % O,
        "function %s/seq/fresh" % P,
    ])
    fn("seq/one", ["scoreboard players set @s rpg_art_sd 0", "scoreboard players set @s rpg_art_sq 1"])
    fn("seq/fresh", [
        "execute if score #d %s matches -1..1 unless score #d %s matches 0 run return run function %s/seq/start" % (O, O, P),
        "scoreboard players set @s rpg_art_sd 0", "scoreboard players set @s rpg_art_sq 1"])
    fn("seq/start", ["scoreboard players operation @s rpg_art_sd = #d %s" % O, "scoreboard players set @s rpg_art_sq 2"])
    fn("seq/done", [
        "execute if score @s rpg_art_sd matches 1 run scoreboard players set #hi %s 1" % O,
        "execute if score @s rpg_art_sd matches -1 run scoreboard players set #hi %s 2" % O,
        "scoreboard players set @s rpg_art_sq 0", "scoreboard players set @s rpg_art_sd 0",
        "execute if score @s rpg_art_hi > #now %s run return run scoreboard players set #hi %s 0" % (O, O),
        "scoreboard players operation @s rpg_art_hi = #now %s" % O,
        "scoreboard players add @s rpg_art_hi %d" % A.HI_CD,
        "scoreboard players operation @s rpg_art_hn = #hi %s" % O,
        "scoreboard players operation @s rpg_art_ht = #now %s" % O,
        "scoreboard players add @s rpg_art_ht 40",
    ])
    # 施放前后
    pre = ["tag @s add rpg.art.me",
           "scoreboard players set #air %s 0" % O,
           "execute if predicate rpg:arts/air run scoreboard players set #air %s 1" % O,
           "execute store result score #base %s run attribute @s minecraft:attack_damage get 10" % O,
           "execute if score @s rpg_art_cls matches 6..7 run function %s/base_ranged" % P]
    fn("pre", pre)
    fn("base_ranged", [
        "# 弓弩：主手的攻击伤害是空手 1 点，换成一支满弓箭的量（长弓 7 + 力量每级 2；劲弩 9）",
        "execute store result score #pw %s run data get entity @s SelectedItem.components.\"minecraft:enchantments\".\"minecraft:power\"" % O,
        "scoreboard players set #base %s 70" % O,
        "execute if score @s rpg_art_cls matches 7 run scoreboard players set #base %s 90" % O,
        "scoreboard players operation #pw %s *= #20 %s" % (O, O),
        "scoreboard players operation #base %s += #pw %s" % (O, O)])
    fn("post", ["tag @s remove rpg.art.me",
                "execute if score #air %s matches 1 run effect give @s minecraft:slow_falling 1 0 true" % O])
    # 命中（as 目标，#d = 十分之一点）
    fn("hit", [
        "execute store result storage rpg:arts h.d float 0.1 run scoreboard players get #d %s" % O,
        "execute if entity %s run return run function %s/hit_by with storage rpg:arts h" % (A.ME, P),
        "function %s/hit_no with storage rpg:arts h" % P])
    fn("hit_by", ["$damage @s $(d) minecraft:player_attack by %s" % A.ME])
    fn("hit_no", ["$damage @s $(d) minecraft:player_attack"])


# ============================================================================ 招式落地
def moves():
    import arts_moves_sword
    arts_moves_sword.build(A)
    for mod in ("arts_moves_melee", "arts_moves_ranged"):
        try:
            m = __import__(mod)
        except ImportError:
            continue
        m.build(A)
    missing = []
    for c, key, name, sk, hi, sw, *_ in A.CLASSES:
        for k in range(1, 6):
            lines = A.REG["skill"].get((c, k))
            if lines is None:
                missing.append("%s·%s" % (name, sk[k - 1]))
                lines = placeholder("c%d_k%d" % (c, k), 0.8)
            fn("c/%d/%d/do" % (c, k), lines)
        for w in (1, 2):
            lines = A.REG["high"].get((c, w))
            if lines is None:
                missing.append("%s·%s" % (name, hi[w - 1]))
                lines = placeholder("c%d_h%d" % (c, w), 2.0)
            big = (A.fx_burst(3.4, pos="^ ^1.4 ^3.5") + A.fx_slash(pos="^ ^1.4 ^3", size=4.0, cross=True, color=A.GOLD) +
                   A.fx_seal(7, life=40)
                   if w == 1 else
                   A.fx_whirl(pos="^ ^1.2 ^2.5", size=3.6, color=A.GOLD) + A.fx_circle(7, life=50) + A.fx_ring(9))
            fn("c/%d/hi%d" % (c, w), lines + big + [A.sound("minecraft:entity.player.attack.crit", 1.0, 0.6),
                                                    A.sound("minecraft:block.beacon.activate", 0.6, 1.8),
                                                    "particle minecraft:end_rod ~ ~1 ~ 0.6 0.6 0.6 0.04 14"])
        for r in range(1, 6):
            lines = A.REG["swap"].get((c, r))
            if lines is None:
                missing.append("%s·切手·%s" % (name, sw[r - 1]))
                lines = placeholder("c%d_s%d" % (c, r), 0.7)
            fn("c/%d/sw%d" % (c, r), A.fx_slash(pos="^ ^1.3 ^2.4", size=2.4, cross=True) + A.fx_crescent(pos="^ ^1.2 ^1.6", size=1.6, color=A.PALE) + lines)
    return missing


def lunge():
    """近战都带突进（用户 2026-12-01「近战武器都要带突进，增加打击感」）：出手前向前踏进 1.5 格（空中斜着往下扑），
    命中时目标身上重击声、暴击火花、顿一下（短暂减速）。"""
    fn("lunge", ["execute if score #air %s matches 1 rotated ~ 35 run function %s/p/lunge/go" % (O, P),
                 "execute unless score #air %s matches 1 run function %s/p/lunge/go" % (O, P),
                 A.sound("minecraft:entity.player.attack.strong", 0.5, 1.3)])
    A.dash("lunge", 1.5, None, particle="minecraft:crit", after=False)
    fn("impact", ["playsound minecraft:entity.player.attack.strong player @a[distance=..16] ~ ~ ~ 0.7 0.9",
                  "particle minecraft:crit ~ ~1 ~ 0.25 0.35 0.25 0.35 8",
                  "particle minecraft:damage_indicator ~ ~1.2 ~ 0.2 0.2 0.2 0.1 2",
                  "effect give @s minecraft:slowness 1 3 true"])


def runes():
    """联动：符文武器（地震 / 潮汐 / 暗影）的 4 号范围招附带符文效果（as/at 施放者，施放后）"""
    has = "execute if items entity @s weapon.mainhand *[minecraft:custom_data~{%s:1b}] run function %s/rune/%s"
    fn("rune", [has % ("quake_tag", P, "quake"), has % ("tide_tag", P, "tide"), has % ("shade_tag", P, "shade")])
    fn("rune/quake", [A.sound("minecraft:entity.warden.attack_impact", 0.8, 0.8), "particle minecraft:block{block_state:\"minecraft:stone\"} ~ ~0.2 ~ 2 0.1 2 0 30"] +
       A.area("rn_quake", 4.5, 0.4, up=0.5, on_hit=A.slow(2, 2)) + A.fx_ring(10, color="#B0A080"))
    fn("rune/tide", [A.sound("minecraft:item.trident.riptide_2", 0.8, 1.2)] +
       A.area("rn_tide", 5.5, None, up=0.5, on_hit=A.pull()) + A.fx_circle(6, color="#62B8F0", life=20))
    fn("rune/shade", [A.sound("minecraft:entity.enderman.teleport", 0.6, 1.4),
                      "effect give @s minecraft:invisibility 2 0 true", "effect give @s minecraft:speed 2 1 true"] +
       A.FX.glyph("smoke", 1.8, "#3D2B4F", pos="^ ^1 ^-1.2", kind="smoke"))


def placeholder(key, mult):
    return [A.sound("minecraft:entity.player.attack.sweep", 0.8, 1.0)] + A.area(
        key, 2.6, mult, fwd=1.6, up=1, fx=["particle minecraft:sweep_attack ~ ~ ~ 0.6 0.2 0.6 0 3"])


# ============================================================================ HUD
def hud():
    L = ["data modify storage rpg:arts hud set value []"]
    for c, key, name, *_ in A.CLASSES:
        # 类别图标 + 名字（图标是 Codex 画的 HUD 字形，A.HUD）
        L.append("execute if score @s rpg_art_cls matches %d run data modify storage rpg:arts hud append value %s"
                 % (c, snbt({"text": "", "italic": False, "extra": [A.hud_glyph("class_" + key),
                                                                     {"text": " %s  " % name, "color": A.C_TAG, "bold": True}]})))
    for c in A.CL:
        for k in range(1, 6):
            L += ["execute if score @s rpg_art_cls matches %d run scoreboard players operation @s rpg_art_s%d = @s %s" % (c, k, ac(c, k))]
    for k in range(1, 6):
        L += ["scoreboard players operation @s rpg_art_s%d -= #now %s" % (k, O),
              "scoreboard players add @s rpg_art_s%d 19" % k,
              "scoreboard players operation @s rpg_art_s%d /= #20 %s" % (k, O)]
        locked = "execute if score @s rpg_art_cls matches 1..7 run function %s/hud/lk%d" % (P, k)
        L.append(locked)
        fn("hud/lk%d" % k, [
            "scoreboard players set #lk %s 0" % O] + [
            "execute if score @s rpg_art_cls matches %d unless score @s %s matches %d.. run scoreboard players set #lk %s 1" % (c, au(c), k - 1, O)
            for c in A.CL if k > 1] + [
            "execute if score #lk %s matches 1 run return run data modify storage rpg:arts hud append value %s"
            % (O, snbt({"text": "", "italic": False, "extra": [A.hud_glyph("slot_%d_lock" % k), {"text": " "}]})),
            "execute if score @s rpg_art_s%d matches 1.. run return run function %s/hud/cd%d" % (k, P, k),
            "data modify storage rpg:arts hud append value %s" % snbt({"text": "", "italic": False, "extra": [A.hud_glyph("slot_%d_ready" % k), {"text": " "}]})])
        # 冷却：灰框 + 剩余秒数
        fn("hud/cd%d" % k, ["data modify storage rpg:arts hud append value %s" % snbt({"text": "", "color": A.C_MUTED, "italic": False, "extra": [
                                A.hud_glyph("slot_%d_cd" % k), {"score": {"name": "@s", "objective": "rpg_art_s%d" % k}}, {"text": " "}]})])
    # 连击 / 高阶 / 切手
    L += [
        "scoreboard players operation @s rpg_art_s6 = @s rpg_art_hi",
        "scoreboard players operation @s rpg_art_s6 -= #now %s" % O,
        "scoreboard players add @s rpg_art_s6 19",
        "scoreboard players operation @s rpg_art_s6 /= #20 %s" % O,
        "execute if score @s rpg_art_s6 matches 1.. run data modify storage rpg:arts hud append value %s"
        % snbt({"text": " ", "color": A.C_MUTED, "italic": False, "extra": [A.hud_glyph("combo_high", "#6A6A6A"), {"text": "高阶 "},
                                                                          {"score": {"name": "@s", "objective": "rpg_art_s6"}}]}),
        "execute unless score @s rpg_art_s6 matches 1.. run data modify storage rpg:arts hud append value %s"
        % snbt({"text": " ", "color": A.C_READY, "italic": False, "extra": [A.hud_glyph("combo_high"), {"text": "高阶"}]}),
        "scoreboard players operation @s rpg_art_s7 = @s rpg_art_sw",
        "scoreboard players operation @s rpg_art_s7 -= #now %s" % O,
        "scoreboard players add @s rpg_art_s7 19",
        "scoreboard players operation @s rpg_art_s7 /= #20 %s" % O,
        "execute if score @s rpg_art_cl2 matches 1.. if score @s rpg_art_s7 matches 1.. run data modify storage rpg:arts hud append value %s"
        % snbt({"text": "  ", "color": A.C_MUTED, "italic": False, "extra": [A.hud_glyph("swap", "#6A6A6A"), {"text": "切手 "},
                                                                           {"score": {"name": "@s", "objective": "rpg_art_s7"}}]}),
        "execute if score @s rpg_art_cl2 matches 1.. unless score @s rpg_art_s7 matches 1.. run data modify storage rpg:arts hud append value %s"
        % snbt({"text": "  ", "color": A.C_READY, "italic": False, "extra": [A.hud_glyph("swap"), {"text": "切手"}]}),
        "execute if score @s rpg_art_ht >= #now %s run function %s/hud/flash" % (O, P),
        'title @s actionbar {storage:"rpg:arts",nbt:"hud[]",interpret:true,separator:""}',
    ]
    fn("hud", L)
    # 高阶连招改成标题（combo → ctitle/hi），这里只剩切手技的提示
    fl = []
    fl.append("execute if score @s rpg_art_hn matches 3 run data modify storage rpg:arts hud append value %s"
              % snbt({"text": "  ", "color": A.C_TAG, "bold": True, "italic": False, "extra": [A.hud_glyph("swap"), {"text": "切手"}]}))
    fn("hud/flash", fl)


# ============================================================================ 解锁页
def pages():
    fill = ["data modify storage rpg:arts pg set value {}",
            "scoreboard players add @s rpg_sp 0",
            "execute store result storage rpg:arts pg.sp int 1 run scoreboard players get @s rpg_sp"]
    # 和力的技能页同一套状态色（add_force：C_LOCK 灰 / C_BODY 可学 / 树色 已学）：
    # 类名与按钮 s<c>：学了额外招数 → 武技金，没学但有技能点 → 正文色，没点 → 灰；招名 m<c><k>：解锁了正文色，没解锁灰
    for c in A.CL:
        fill += ["scoreboard players add @s %s 0" % au(c),
                 "execute store result storage rpg:arts pg.c%d int 1 run scoreboard players get @s %s" % (c, au(c)),
                 "data modify storage rpg:arts pg.s%d set value \"%s\"" % (c, A.C_DIM),
                 "execute if score @s rpg_sp matches 1.. run data modify storage rpg:arts pg.s%d set value \"%s\"" % (c, A.C_BODY),
                 "execute if score @s %s matches 1.. run data modify storage rpg:arts pg.s%d set value \"%s\"" % (au(c), c, A.C_TAG)]
        for k in range(2, 6):
            fill += ["data modify storage rpg:arts pg.m%d%d set value \"%s\"" % (c, k, A.C_DIM),
                     "execute if score @s %s matches %d.. run data modify storage rpg:arts pg.m%d%d set value \"%s\"" % (au(c), k - 1, c, k, A.C_BODY)]
    fn("page/fill", fill)
    # 版式照力的技能页（add_force.pages）：技能点行 → 灰色说明 → 逐条内容（名字状态色加粗、数灰、招名正文色 / 未解锁灰）
    body = [t("技能点 ", A.C_MUTED), t("$(sp)", A.C_TAG, True), t("\n"),
            t(("拿着武器双击 F 进入格斗模式，Shift+F 退出。选中 1–5 格右键放技能（各 %d 秒冷却），第 9 格右键用武器原本的主动技，F 换副手并放切手技。"
               "1.5 秒内接下一招算连招，12345 或 54321 打满是高阶连招（之后 %d 秒内置冷却）。第 1 招自带，第 2–5 招按顺序各 1 点技能点。")
              % (A.COOLDOWN // 20, A.HI_CD // 20), "#797979"), t("\n")]
    actions = []
    for c, key, name, sk, hi, sw, desc, hdesc, sdesc in A.CLASSES:
        body += [t("\n"), {"text": name, "color": "$(s%d)" % c, "bold": True, "italic": False}, t("  $(c%d)/4　" % c, A.C_MUTED),
                 t(sk[0], A.C_BODY)]
        for k in range(2, 6):
            body += [t(" · ", A.C_MUTED), {"text": sk[k - 1], "color": "$(m%d%d)" % (c, k), "bold": False, "italic": False}]
        tip = ["", t(name, A.C_TAG, True)]
        for k in range(5):
            tip += [t("\n%d %s" % (k + 1, sk[k]), A.C_BODY, True), t("  " + desc[k], A.C_MUTED)]
        tip += [t("\n正序 " + hi[0], "#FFD85A", True), t("  " + hdesc[0], A.C_MUTED),
                t("\n逆序 " + hi[1], "#FFD85A", True), t("  " + hdesc[1], A.C_MUTED),
                t("\n第 2–5 招按顺序各 1 点技能点", "#797979")]
        actions.append({"label": {"text": "%s $(c%d)/4 ＋" % (name, c), "color": "$(s%d)" % c, "bold": True, "italic": False},
                        "tooltip": tip, "width": 150,
                        "action": {"type": "minecraft:run_command", "command": "/trigger %s set %d" % (A.DO, 10 + c)}})
    actions.append({"label": t("返回原质", A.C_TAG, True), "width": 150,
                    "action": {"type": "minecraft:run_command", "command": "/trigger rpg_sef_do set 20"}})
    # 顶上的页签条和力的技能页一样（add_panel_v2.force_bars 在本脚本之前跑、够不着这页，这里直接用它的 tab_bar）
    import add_panel_v2 as PV
    doc = {"type": "minecraft:multi_action", "title": ["", t("技能 · ", A.C_MUTED), t("武技", A.C_TAG, True)],
           "body": [PV.tab_bar(3), {"type": "minecraft:plain_message", "width": 330, "contents": [""] + body}],
           "actions": actions, "columns": 2, "can_close_with_escape": True, "pause": False,
           "after_action": "close", "exit_action": {"label": t("合上", A.C_MUTED)}}
    fn("page/show", ["function %s/page/fill" % P, "function %s/page/p with storage rpg:arts pg" % P])
    fn("page/p", ["$dialog show @s " + J(doc)])
    press = ["scoreboard players operation #do %s = @s %s" % (O, A.DO), "scoreboard players set @s %s 0" % A.DO,
             "scoreboard players enable @s %s" % A.DO]
    for c in A.CL:
        press.append("execute if score #do %s matches %d run function %s/learn/%d" % (O, 10 + c, P, c))
    press.append("function %s/page/show" % P)
    fn("press", press)
    for c, key, name, sk, *_ in A.CLASSES:
        L = ["execute if score @s %s matches 4.. run return run function %s/say {m:\"%s的五招都已解锁\"}" % (au(c), P, name),
             "execute unless score @s rpg_sp matches 1.. run return run function %s/say {m:\"技能点不够\"}" % P,
             "scoreboard players remove @s rpg_sp 1",
             "scoreboard players add @s %s 1" % au(c),
             "playsound minecraft:block.enchantment_table.use player @s ~ ~ ~ 1 1.2"]
        for k in range(2, 6):
            L.append("execute if score @s %s matches %d run function %s/say {m:\"%s解锁「%s」\"}" % (au(c), k - 1, P, name, sk[k - 1]))
        fn("learn/%d" % c, L)


# ============================================================================ 资源、标签、补丁
def data():
    wj("rpg/tags/entity_type/arts_target.json", {"values": ["#rpg:seal_hostile", "minecraft:player"]})
    src = os.path.join(DP, "data", "rpg", "tags", "block", "force", "pass.json")
    vals = json.load(io.open(src, encoding="utf-8"))["values"] if os.path.exists(src) else ["#minecraft:replaceable"]
    wj("rpg/tags/block/arts/pass.json", {"values": vals})
    wj("rpg/predicate/arts/air.json", {"condition": "minecraft:entity_properties", "entity": "this",
                                       "predicate": {"flags": {"is_on_ground": False}}})
    wj("rpg/advancement/arts/use.json", {"criteria": {"use": {"trigger": "minecraft:using_item", "conditions": {
        "item": {"predicates": {"minecraft:custom_data": "{rpg_art:{}}"}}}}}, "rewards": {"function": P + "/use"}})
    wj("rpg/advancement/arts/dim.json", {"criteria": {"d": {"trigger": "minecraft:changed_dimension"}},
                                         "rewards": {"function": P + "/dim"}})
    for name, entry in (("tick", P + "/tick"), ("load", P + "/load")):
        path = os.path.join(DP, "data", "minecraft", "tags", "function", name + ".json")
        doc = json.load(io.open(path, encoding="utf-8"))
        if entry not in doc["values"]:
            doc["values"].append(entry)
        with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(doc, fh, ensure_ascii=False, indent=2)


def patches():
    # HUD：格斗模式里，没有蓄力、没有一次性提示时，状态行换成武技行
    s = read("hud/hud.mcfunction")
    line = "execute if entity @s[tag=rpg.art.on,scores={rpg_hud_t=..0,rpg_hud_mt=..0}] run return run function rpg:arts/hud\n"
    anchor = "execute if entity @s[scores={rpg_hud_t=..0,rpg_hud_mt=..0}] run function rpg:hud/status"
    if line not in s:
        assert anchor in s, "hud/hud 里找不到状态行"
        s = s.replace(anchor, line + anchor, 1)
        write("hud/hud.mcfunction", s)
    # 锻造符石的 F：格斗模式里不放（F 归换手）；模式外延后 0.3 秒，好认出双击
    s = read("forge/stone/swap.mcfunction")
    guard = "execute if entity @s[tag=rpg.art.on] run return 0"
    if guard not in s:
        assert "scoreboard players set #cast rpg_fg 1" in s
        s = guard + "\n" + s.replace("scoreboard players set #cast rpg_fg 1", "function rpg:arts/fstone")
        write("forge/stone/swap.mcfunction", s)
    # 武器原本的右键主动技：格斗模式里只在第 9 格（武器本体的镜像）生效，技能格的右键归武技
    # 插在各奖励函数撤销进度那一行之后（先撤销，不然进度一直挂着、以后再也不响）
    guard9 = ("execute if entity @s[tag=rpg.art.on] unless items entity @s weapon.mainhand "
              "*[minecraft:custom_data~{rpg_art:{k:9}}] run return 0")
    adir = os.path.join(DP, "data", "rpg", "advancement")
    n_g, miss = 0, []
    for root, _ds, fs in os.walk(adir):
        for f in fs:
            if not f.endswith(".json"):
                continue
            ap = os.path.join(root, f)
            doc = json.load(io.open(ap, encoding="utf-8"))
            trig = {c.get("trigger") for c in doc.get("criteria", {}).values()}
            if not trig & {"minecraft:using_item", "minecraft:shot_crossbow"}:
                continue
            reward = doc.get("rewards", {}).get("function", "")
            aid = "rpg:" + os.path.relpath(ap, adir).replace(os.sep, "/")[:-5]
            if not reward.startswith("rpg:") or reward == P + "/use":
                continue
            rel = reward[4:] + ".mcfunction"
            if not os.path.exists(os.path.join(FUNC, rel)):
                continue
            body = read(rel)
            if guard9 in body:
                n_g += 1
                continue
            lines = body.split(NL)
            at = next((i for i, l in enumerate(lines) if l.strip() == "advancement revoke @s only " + aid), None)
            if at is None:
                miss.append(rel)
                continue
            lines.insert(at + 1, guard9)
            write(rel, NL.join(lines))
            n_g += 1
    print("arts: 第 9 格主动技守卫 %d 处%s" % (n_g, ("，没找到撤销行：" + ", ".join(miss)) if miss else ""))
    # 进出别的「收背包」玩法前先退出格斗模式
    # 序章：构建时 prologue_multi 在后面才把原树复制成四个战场；单独重跑时原树已经换成调度，补到四个副本上
    rels = ["onboard/stash/put.mcfunction", "daath_fight/begin.mcfunction"]
    for pre in ["prologue"] + ["prologue_i%d" % i for i in range(1, 5)]:
        rels += ["%s/iso/save.mcfunction" % pre, "%s/iso/restore.mcfunction" % pre]
    done = 0
    for rel in rels:
        if os.path.exists(os.path.join(FUNC, rel)):
            patch_top(rel, "function rpg:arts/exit_if")
            done += 1
    assert done >= 4, "退出补丁只打上了 %d 处" % done
    # 原质页加「武技」按钮：紧跟「技能」（力的技能页），两个技能入口挨着；没有「技能」那行就放在「返回面板」之前
    btn = {"label": t("武技", A.C_TAG, True), "action": {"type": "minecraft:run_command", "command": "/trigger %s set 1" % A.DO}}
    rel = "sephira/page/open.mcfunction"
    s = read(rel)
    if "rpg_art_do set 1" not in s:
        lines = s.split("\n")
        at = next((i + 1 for i, l in enumerate(lines) if "rpg_fo_do set 9" in l and "ui.actions append" in l), None)
        if at is None:
            at = next(i for i, l in enumerate(lines) if "返回面板" in l and "ui.actions append" in l)
        lines.insert(at, "data modify storage rpg:panel ui.actions append value " + J(btn))
        write(rel, "\n".join(lines))
    # 武技页顶上亮的是「力」页签：没觉醒的人点「力」看到的说明页也要能进武技（加了按钮，默认的「‹ 生命之树」就得自己补上）
    rel = "panel/v2/force.mcfunction"
    if os.path.exists(os.path.join(FUNC, rel)):
        s = read(rel)
        show = "function rpg:panel/ui/show with storage rpg:panel ui"
        if "rpg_art_do set 1" not in s:
            assert show in s, "panel/v2/force 里找不到 ui/show"
            back = {"label": {"text": "‹ 生命之树", "color": "#9C9A94", "bold": False, "italic": False},
                    "action": {"type": "minecraft:run_command", "command": "/trigger rpg_panel set 8"}}
            add = ("data modify storage rpg:panel ui.actions append value " + J(btn) + "\n"
                   "data modify storage rpg:panel ui.actions append value " + J(back) + "\n")
            write(rel, s.replace(show, add + show, 1))


def main():
    shutil.rmtree(A.OUT, ignore_errors=True)
    os.makedirs(A.OUT)
    missing = moves()          # 先登记招式（原语会登记持续多段 / 区域的编号）
    runes()
    lunge()
    # 招式模块里的限时属性修饰（p/<键>/sweep）：每秒也巡检一次。玩家在生效中下线时计划任务会断，回来靠这里摘掉。
    sweeps = sorted(d for d in os.listdir(os.path.join(A.OUT, "p")) if os.path.exists(os.path.join(A.OUT, "p", d, "sweep.mcfunction")))
    fn("sweeps", ["function %s/p/%s/sweep" % (P, d) for d in sweeps] or ["return 0"])
    load()
    classify()
    tick()
    enter_exit()
    cast()
    hud()
    pages()
    data()
    patches()
    A.FX.build()
    print("arts: %d functions, %d repeats, %d zones; placeholder moves: %d%s" % (
        A.COUNT[0], len(A.REP), len(A.ZONES), len(missing), (" (" + "、".join(missing[:8]) + ("…" if len(missing) > 8 else "") + ")") if missing else ""))


if __name__ == "__main__":
    main()
