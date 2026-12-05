# -*- coding: utf-8 -*-
"""路西法终战 · 四阶段「艾斯卡顿（Eschaton）」完整玩法逻辑（生命 1000）。

招式与机制：
  1. 冲锋（Charge）：锁定 1 名玩家蓄力 1s（yaw 预警带），直线冲锋穿过坑底（每刻 2 伤，绕过无敌帧）。
  2. 虚空喷吐（Void Spew）：抛出 6 颗虚空弹（2s 后 r=4 爆炸 14 伤）+ 3 团虚空蛞蝓（落地化虚空斑，
     踩中得 3s 虚空触印：受到伤害 +25%）。
  3. 末影螨散落（Endermite Scatter）：掉下 6 只末影螨（2 只高伤高血精英 + 4 只普通，严守上限 10）。
  4. 末影螨盛宴（Endermite Feast）：把场上活螨全部拖回吸收，每只回复 15 生命。
  5. 虚空池（Void Pool）：无敌沉入坑心池中，池半径 +2（4 → 12，U12，池面每秒 3 伤），
     跃出后衔接「虚空拉扯」或「激光风车」。
  6. 虚空拉扯（Void Pull，全场最多 2 次）：持续 5s 拉向池心 + 外圈周期爆炸 + 刷不受拉扯的末影螨（上限 10）；
     第 2 次召唤米迦勒虚影 4（拉扯力减半 + 外圈爆炸提前 1s 预警）。
  7. 激光风车（Laser Pinwheel）：场边升起 6 块虚空水晶，分 3 轮发射能量弹（满血 8 发 → 残血 16 发，
     同时在场严格 <= 48 颗）；能量弹击中水晶随机折射（refract）。
  8. 七罪归一（大招，血量 300 触发一次，全程 16s）：六柱依次间隔 2s 复燃放弱化罪约（0.5x + 契约联动），
     最后傲慢柱复燃 + 冠冕光爆 + 万蛇加冕收尾，L20。
  9. 狂暴（血量 150 起）：普攻/招式间隔缩短 30%，激光风车每 20s 必出一次，L21；
     同时触发「逆圣化」：场内魔化 >= 50 的玩家伤害 +30%、免疫虚空触印至战终（fx/sanctify + U13）。
"""

import math

import rpg_ui_style as ui
from lucifer_final_lib import (
    B, BAR_RANGE, CAP_BOLT, CAP_MITE, FIGHT, LUF, MAX, O, REAL_ANY, REAL_P,
    SURV, UNIT, boss_dmg_player, every_n, spawn_rig_lines, store_pos_xyz,
    store_pos_xz,
)


def _anim(clip):
    return "execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:eschaton/anim/%s" % clip


def build(wr):
    # ---- 四阶段生成（由 #rpg:lufinal/cut_end C 或调试指令调用，at 坑心）
    wr.w("stage/begin4", [
        "# 生成四阶段「艾斯卡顿（复仇形态）」载体与前端模型 rig（at 坑心）",
        "execute as @e[%s] run function %s/clear_unit" % (UNIT, B),
        "execute as @e[tag=rpg.lub.rig] run function %s/clear_unit" % B,
        "summon minecraft:vindicator ~ ~1 ~ {Tags:[\"rpg.lub\",\"rpg.demon\",\"rpg.lu.phase4\",\"rpg.lub.s4\",\"rpg.lub.new\"],"
        "Silent:1b,PersistenceRequired:1b,"
        "CustomName:[{\"text\":\"[终战]\",\"color\":\"%s\",\"bold\":true,\"italic\":false},{\"text\":\"艾斯卡顿\",\"color\":\"%s\",\"bold\":false,\"italic\":false}],"
        "Health:%df,active_effects:[{id:\"minecraft:invisibility\",duration:-1,amplifier:0,show_particles:0b}],"
        "attributes:[{id:\"minecraft:max_health\",base:%df},{id:\"minecraft:attack_damage\",base:0f},"
        "{id:\"minecraft:armor\",base:12f},{id:\"minecraft:movement_speed\",base:0.26f},"
        "{id:\"minecraft:follow_range\",base:64f},{id:\"minecraft:knockback_resistance\",base:1.0f},"
        "{id:\"minecraft:scale\",base:3.0f}],drop_chances:{mainhand:0f,offhand:0f}}"
        % (ui.BROADCAST_HOLY, ui.BROADCAST_NAME, MAX, MAX),
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_h %d" % (UNIT, MAX),
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_dm_lord 1" % UNIT,
        "scoreboard players set @e[%s,tag=rpg.lub.new] %s 4" % (UNIT, O),
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_c 0" % UNIT,
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_st 0" % UNIT,
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_sk 0" % UNIT,
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_t 0" % UNIT,
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_cd 50" % UNIT,
        "execute as @e[%s,tag=rpg.lub.new,limit=1] run function %s/refill" % (UNIT, B),
        "tag @e[%s,tag=rpg.lub.new] add rpg.lub.hp" % UNIT,
        "tag @e[%s,tag=rpg.lub.new] remove rpg.lub.new" % UNIT,
    ] + spawn_rig_lines("rpg:eschaton/summon", "rpg.lub.rig", invuln=True) + [
        _anim("spawn"),
        "scoreboard players set #fight %s 1" % O,
        "scoreboard players set #stage %s 4" % O,
        "scoreboard players set #empty %s 0" % O,
        "scoreboard players set #wipe_t %s 0" % O,
        "scoreboard players set #borrow_pct %s 0" % O,
        "scoreboard players set #keep_pos %s 0" % O,
        "scoreboard players set #pool_r %s 4" % O,
        "scoreboard players set #pull_n %s 0" % O,
        "scoreboard players set #enraged %s 0" % O,
        "scoreboard players set #sins_one_done %s 0" % O,
        "scoreboard players set #pinwheel_cd %s 0" % O,
        "scoreboard players set #m4_active %s 0" % O,
        "scoreboard players set #s4_rot %s 0" % O,
        "function %s/fx/pool/radius {r:4}" % LUF,
        "bossbar set rpg:lucifer_boss name {\"text\":\"艾斯卡顿 · The Eschaton\",\"color\":\"%s\"}" % ui.BROADCAST_HOLY,
        "bossbar set rpg:lucifer_boss max %d" % MAX,
        "bossbar set rpg:lucifer_boss value %d" % MAX,
        "bossbar set rpg:lucifer_boss visible true",
        "function %s/bar/stage {n:4}" % LUF,
    ])

    # ---- 四阶段本体每刻（as/at 艾斯卡顿载体）
    wr.w("p4/tick", [
        "tp @e[tag=rpg.lub.rig,limit=1] ~ ~ ~ ~ 0",
        "scoreboard players add @s rpg_lub_c 1",
        "# 血量 <= 150：立刻触发狂暴 + 逆圣化（全场一次）",
        "execute if score #enraged %s matches 0 if score @s rpg_lub_h matches ..150 run function %s/p4/enrage" % (O, B),
        "# 狂暴期激光风车每 20s 必出计时",
        "execute if score #enraged %s matches 1 if score #pinwheel_cd %s matches 1.. run scoreboard players remove #pinwheel_cd %s 1" % (O, O, O),
        "execute if score @s rpg_lub_st matches 1 run return run function %s/p4/skill_tick" % B,
        "# 血量 <= 300：七罪归一（全场一次，优先级最高）",
        "execute if score #sins_one_done %s matches 0 if score @s rpg_lub_h matches ..300 run return run function %s/p4/sins_one/start" % (O, B),
        "# 狂暴 20s 到点必出激光风车",
        "execute if score #enraged %s matches 1 if score #pinwheel_cd %s matches ..0 run return run function %s/p4/pinwheel/force" % (O, O, B),
        "execute if score @s rpg_lub_cd matches 1.. run return run scoreboard players remove @s rpg_lub_cd 1",
        "execute if entity @a[distance=..58,%s] run function %s/p4/pick" % (SURV, B),
    ])

    wr.w("p4/skill_tick", [
        "scoreboard players add @s rpg_lub_t 1",
        "execute if score @s rpg_lub_sk matches 41 run return run function %s/p4/charge/tick" % B,
        "execute if score @s rpg_lub_sk matches 42 run return run function %s/p4/spew/tick" % B,
        "execute if score @s rpg_lub_sk matches 43 run return run function %s/p4/scatter/tick" % B,
        "execute if score @s rpg_lub_sk matches 44 run return run function %s/p4/feast/tick" % B,
        "execute if score @s rpg_lub_sk matches 45 run return run function %s/p4/pool/tick" % B,
        "execute if score @s rpg_lub_sk matches 46 run return run function %s/p4/pull/tick" % B,
        "execute if score @s rpg_lub_sk matches 47 run return run function %s/p4/pinwheel/tick" % B,
        "execute if score @s rpg_lub_sk matches 48 run return run function %s/p4/sins_one/tick" % B,
        "function %s/p4/free" % B,
    ])

    wr.w("p4/free", [
        "scoreboard players set @s rpg_lub_st 0",
        "scoreboard players set @s rpg_lub_sk 0",
        "scoreboard players set @s rpg_lub_t 0",
        "data merge entity @s {NoAI:0b,Invulnerable:0b}",
        "execute if score #enraged %s matches 0 run scoreboard players set @s rpg_lub_cd 60" % O,
        "# 狂暴：间隔缩短 30%（60 -> 42 刻）",
        "execute if score #enraged %s matches 1 run scoreboard players set @s rpg_lub_cd 42" % O,
        _anim("walk"),
    ])

    wr.w("p4/pick", [
        "scoreboard players add #s4_rot %s 1" % O,
        "execute if score #s4_rot %s matches 5.. run scoreboard players set #s4_rot %s 0" % (O, O),
        "execute if score #s4_rot %s matches 0 run return run function %s/p4/charge/start" % (O, B),
        "execute if score #s4_rot %s matches 1 run return run function %s/p4/spew/start" % (O, B),
        "execute if score #s4_rot %s matches 2 run return run function %s/p4/scatter/start" % (O, B),
        "execute if score #s4_rot %s matches 3 run return run function %s/p4/feast/start" % (O, B),
        "function %s/p4/pool/start" % B,
    ])

    # ---- 狂暴 + 逆圣化（血量 <= 150）
    wr.w("p4/enrage", [
        "scoreboard players set #enraged %s 1" % O,
        "scoreboard players set #pinwheel_cd %s 400" % O,
        "function %s/fx/enrage/on" % LUF,
        "function %s/vo/say {id:\"L21\"}" % LUF,
        "# 逆圣化：场内魔化 >= 50 的玩家负负得正（+30% 伤害、免疫虚空触印至战终）",
        "execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] as @e[%s,distance=..%d,scores={rpg_taint=50..}] at @s run function %s/p4/sanctify_player"
        % (REAL_ANY, BAR_RANGE, B),
    ])
    wr.w("p4/sanctify_player", [
        "tag @s add rpg.lub.sanct",
        "scoreboard players set @s rpg_lub_vm 0",
        "function %s/fx/sanctify" % LUF,
        "function %s/say/u13" % LUF,
    ])

    # ---- 1) 冲锋（sk=41）：1s 蓄力预警带 → 直线冲锋 24 刻，路径每刻 2 伤（bypasses_cooldown）
    wr.w("p4/charge/start", [
        "scoreboard players set @s rpg_lub_st 1",
        "scoreboard players set @s rpg_lub_sk 41",
        "scoreboard players set @s rpg_lub_t 0",
        "data merge entity @s {NoAI:1b}",
        "execute facing entity @a[distance=..58,%s,limit=1,sort=nearest] feet run tp @s ~ ~ ~ ~ 0" % SURV,
        "execute store result storage rpg:lub_m m.yaw int 1 run data get entity @s Rotation[0] 1",
        "function %s/fx/charge/warn with storage rpg:lub_m m" % LUF,
        _anim("charge"),
    ])
    wr.w("p4/charge/tick", [
        "execute if score @s rpg_lub_t matches 20..44 run function %s/p4/charge/step" % B,
        "execute if score @s rpg_lub_t matches 45.. run function %s/p4/charge/end" % B,
    ])
    wr.w("p4/charge/step", [
        "# 保持在坑底半径 54 格以内冲锋",
        "execute positioned ^ ^ ^1.4 if entity @e[type=minecraft:marker,tag=rpg.lub.center,distance=..54] run tp @s ~ ~ ~",
        "function %s/fx/charge/dash" % LUF,
        "execute as @a[distance=..2.8,%s] run function %s/p4/charge/dmg" % (SURV, B),
    ])
    wr.w("p4/charge/dmg", [boss_dmg_player(2, "rpg:lufinal_charge")])
    wr.w("p4/charge/end", [
        "function %s/fx/charge/end" % LUF,
        "function %s/p4/free" % B,
    ])

    # ---- 2) 虚空喷吐（sk=42）：6 颗虚空弹（2s 后 r=4 炸 14 伤）+ 3 团虚空蛞蝓（落地成虚空斑 → 3s 虚空触印）
    wr.w("p4/spew/start", [
        "scoreboard players set @s rpg_lub_st 1",
        "scoreboard players set @s rpg_lub_sk 42",
        "scoreboard players set @s rpg_lub_t 0",
        "data merge entity @s {NoAI:1b}",
        _anim("void_spew"),
    ])
    wr.w("p4/spew/tick", [
        "execute if score @s rpg_lub_t matches 10 run function %s/p4/spew/fire" % B,
        "execute if score @s rpg_lub_t matches 34.. run function %s/p4/free" % B,
    ])
    wr.w("p4/spew/fire", [
        "# 点名最多 4 名玩家 + 2 个固定散落点，共 6 颗虚空弹",
        "scoreboard players set #orb_n %s 0" % O,
        "execute as @a[distance=..56,%s,limit=4,sort=random] at @s run function %s/p4/spew/drop_orb" % (SURV, B),
        "execute if score #orb_n %s matches ..5 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~12 ~ ~8 run function %s/p4/spew/drop_orb" % (O, B),
        "execute if score #orb_n %s matches ..5 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~-12 ~ ~-8 run function %s/p4/spew/drop_orb" % (O, B),
        "execute if score #orb_n %s matches ..5 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~-8 ~ ~12 run function %s/p4/spew/drop_orb" % (O, B),
        "execute if score #orb_n %s matches ..5 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~8 ~ ~-12 run function %s/p4/spew/drop_orb" % (O, B),
        "execute if score #orb_n %s matches ..5 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~16 ~ ~ run function %s/p4/spew/drop_orb" % (O, B),
        "# 同时甩出 3 团虚空蛞蝓（1s 后落地成虚空斑）",
        "execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~10 ~ ~-6 run function %s/p4/spew/drop_slug" % B,
        "execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~-10 ~ ~6 run function %s/p4/spew/drop_slug" % B,
        "execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~ ~ ~14 run function %s/p4/spew/drop_slug" % B,
    ])
    wr.w("p4/spew/drop_orb", [
        "scoreboard players add #orb_n %s 1" % O,
        "summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.vorb\",\"rpg.lub.vo_new\"]}",
        "scoreboard players set @e[tag=rpg.lub.vo_new] rpg_lub_t 40",
        "execute as @e[tag=rpg.lub.vo_new,limit=1] at @s run function %s/p4/spew/fx_orb" % B,
        "tag @e[tag=rpg.lub.vo_new] remove rpg.lub.vo_new",
    ])
    wr.w("p4/spew/fx_orb", store_pos_xz() + [
        "data modify storage rpg:lub_m m.r set value 4",
        "data modify storage rpg:lub_m m.t set value 40",
        "execute as @e[%s,limit=1] at @s run function %s/fx/spew/orb with storage rpg:lub_m m" % (UNIT, LUF),
        "function %s/fx/warn_circle with storage rpg:lub_m m" % LUF,
    ])
    wr.w("p4/spew/orb_tick", [
        "scoreboard players remove @s rpg_lub_t 1",
        "execute if score @s rpg_lub_t matches 1.. run return 0",
    ] + store_pos_xz() + [
        "function %s/fx/spew/boom with storage rpg:lub_m m" % LUF,
        "execute as @a[distance=..4,%s] run function %s/p4/spew/orb_dmg" % (SURV, B),
        "kill @s",
    ])
    wr.w("p4/spew/orb_dmg", [boss_dmg_player(14, "minecraft:magic")])
    wr.w("p4/spew/drop_slug", [
        "summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.vslug\",\"rpg.lub.vs_new\"]}",
        "scoreboard players set @e[tag=rpg.lub.vs_new] rpg_lub_t 20",
        "execute as @e[tag=rpg.lub.vs_new,limit=1] at @s run function %s/p4/spew/fx_slug" % B,
        "tag @e[tag=rpg.lub.vs_new] remove rpg.lub.vs_new",
    ])
    wr.w("p4/spew/fx_slug", store_pos_xz() + [
        "execute as @e[%s,limit=1] at @s run function %s/fx/spew/slug with storage rpg:lub_m m" % (UNIT, LUF),
    ])
    wr.w("p4/spew/slug_tick", [
        "scoreboard players remove @s rpg_lub_t 1",
        "execute if score @s rpg_lub_t matches 1.. run return 0",
        "function %s/puddle/spawn_here" % B,
        "kill @s",
    ])

    # ---- 3) 末影螨散落（sk=43）：6 只末影螨（2 只带锋利高血 + 4 只普通，严守总上限 10）
    wr.w("p4/scatter/start", [
        "execute store result score #nm %s if entity @e[tag=rpg.lub.mite]" % O,
        "execute if score #nm %s matches %d.. run return run function %s/p4/spew/start" % (O, CAP_MITE, B),
        "scoreboard players set @s rpg_lub_st 1",
        "scoreboard players set @s rpg_lub_sk 43",
        "scoreboard players set @s rpg_lub_t 0",
        "data merge entity @s {NoAI:1b}",
        _anim("endermite_scatter"),
        "function %s/fx/mites/scatter" % LUF,
    ])
    wr.w("p4/scatter/tick", [
        "execute if score @s rpg_lub_t matches 14 run function %s/p4/scatter/spawn6" % B,
        "execute if score @s rpg_lub_t matches 28.. run function %s/p4/free" % B,
    ])
    wr.w("p4/scatter/spawn6", [
        "execute positioned ~3 ~ ~ run function %s/p4/scatter/one_sharp" % B,
        "execute positioned ~-3 ~ ~ run function %s/p4/scatter/one_sharp" % B,
        "execute positioned ~ ~ ~3 run function %s/p4/scatter/one_norm" % B,
        "execute positioned ~ ~ ~-3 run function %s/p4/scatter/one_norm" % B,
        "execute positioned ~2 ~ ~2 run function %s/p4/scatter/one_norm" % B,
        "execute positioned ~-2 ~ ~-2 run function %s/p4/scatter/one_norm" % B,
    ])
    wr.w("p4/scatter/one_sharp", [
        "execute store result score #nm %s if entity @e[tag=rpg.lub.mite]" % O,
        "execute if score #nm %s matches %d.. run return 0" % (O, CAP_MITE),
        "summon minecraft:endermite ~ ~ ~ {PersistenceRequired:1b,Health:16f,"
        "Tags:[\"rpg.lub.mite\",\"rpg.lub.mite_sharp\",\"rpg.lub.mob\"],"
        "attributes:[{id:\"minecraft:max_health\",base:16f},{id:\"minecraft:attack_damage\",base:5.5f}]}",
    ])
    wr.w("p4/scatter/one_norm", [
        "execute store result score #nm %s if entity @e[tag=rpg.lub.mite]" % O,
        "execute if score #nm %s matches %d.. run return 0" % (O, CAP_MITE),
        "summon minecraft:endermite ~ ~ ~ {PersistenceRequired:1b,Health:12f,"
        "Tags:[\"rpg.lub.mite\",\"rpg.lub.mob\"],"
        "attributes:[{id:\"minecraft:max_health\",base:12f},{id:\"minecraft:attack_damage\",base:3f}]}",
    ])

    # ---- 4) 末影螨盛宴（sk=44）：场上活螨全部吸回体内，每只回 15 血
    wr.w("p4/feast/start", [
        "execute unless entity @e[tag=rpg.lub.mite] run return run function %s/p4/charge/start" % B,
        "scoreboard players set @s rpg_lub_st 1",
        "scoreboard players set @s rpg_lub_sk 44",
        "scoreboard players set @s rpg_lub_t 0",
        "data merge entity @s {NoAI:1b}",
        _anim("endermite_feast"),
        "execute as @e[tag=rpg.lub.mite] at @s run function %s/fx/mites/link" % LUF,
    ])
    wr.w("p4/feast/tick", [
        "execute if score @s rpg_lub_t matches 20 run function %s/p4/feast/absorb" % B,
        "execute if score @s rpg_lub_t matches 34.. run function %s/p4/free" % B,
    ])
    wr.w("p4/feast/absorb", [
        "execute store result score #mcnt %s if entity @e[tag=rpg.lub.mite]" % O,
        "execute if score #mcnt %s matches ..0 run return 0" % O,
        "scoreboard players set #k %s 150" % O,
        "scoreboard players operation #mcnt %s *= #k %s" % (O, O),
        "execute store result score #h %s run data get entity @s Health 10" % O,
        "scoreboard players operation #h %s += #mcnt %s" % (O, O),
        "execute if score #h %s matches %d.. run scoreboard players set #h %s %d" % (O, MAX * 10, O, MAX * 10),
        "execute store result entity @s Health float 0.1 run scoreboard players get #h %s" % O,
        "execute as @e[tag=rpg.lub.mite] run tp @s ~ -256 ~",
        "kill @e[tag=rpg.lub.mite]",
        "function %s/read_hp" % B,
    ])

    # ---- 5) 虚空池（sk=45）：无敌沉入坑心，池半径 +2（4->12 + U12），跃出后接虚空拉扯或激光风车
    wr.w("p4/pool/start", [
        "scoreboard players set @s rpg_lub_st 1",
        "scoreboard players set @s rpg_lub_sk 45",
        "scoreboard players set @s rpg_lub_t 0",
        "tp @s @e[type=minecraft:marker,tag=rpg.lub.center,limit=1]",
        "data merge entity @s {NoAI:1b,Invulnerable:1b}",
        _anim("void_pool"),
        "function %s/fx/pool/sink" % LUF,
        "# 污染没有尽头：每次用虚空池半径 +2（4 -> 12）",
        "execute if score #pool_r %s matches ..10 run function %s/p4/pool/grow" % (O, B),
    ])
    wr.w("p4/pool/grow", [
        "scoreboard players add #pool_r %s 2" % O,
        "execute if score #pool_r %s matches 13.. run scoreboard players set #pool_r %s 12" % (O, O),
        "execute store result storage rpg:lub_m m.r int 1 run scoreboard players get #pool_r %s" % O,
        "execute store result storage rpg:lub_m m.n int 1 run scoreboard players get #pool_r %s" % O,
        "function %s/fx/pool/radius with storage rpg:lub_m m" % LUF,
        "execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] as @e[%s,distance=..%d] run function %s/say/u12 with storage rpg:lub_m m"
        % (REAL_P, BAR_RANGE, LUF),
    ])
    wr.w("p4/pool/tick", [
        "execute if score @s rpg_lub_t matches 30 run function %s/p4/pool/rise" % B,
    ])
    wr.w("p4/pool/rise", [
        "data merge entity @s {Invulnerable:0b}",
        "function %s/fx/pool/rise" % LUF,
        "# 虚空拉扯全场最多两次，且交替于激光风车",
        "execute if score #pull_n %s matches ..1 if score #pool_alt %s matches 0 run return run function %s/p4/pool/go_pull" % (O, O, B),
        "scoreboard players set #pool_alt %s 0" % O,
        "function %s/p4/pinwheel/start" % B,
    ])
    wr.w("p4/pool/go_pull", [
        "scoreboard players set #pool_alt %s 1" % O,
        "function %s/p4/pull/start" % B,
    ])

    # ---- 6) 虚空拉扯（sk=46，全场最多 2 次）：5s 向池心拉 + 外圈爆炸 + 不受拉扯的末影螨；第 2 次米迦勒 4
    wr.w("p4/pull/start", [
        "execute if score #pull_n %s matches 2.. run return run function %s/p4/pinwheel/start" % (O, B),
        "scoreboard players add #pull_n %s 1" % O,
        "scoreboard players set @s rpg_lub_st 1",
        "scoreboard players set @s rpg_lub_sk 46",
        "scoreboard players set @s rpg_lub_t 0",
        "scoreboard players set #m4_active %s 0" % O,
        "data merge entity @s {NoAI:1b}",
        _anim("void_pull"),
        "function %s/fx/pull/start" % LUF,
        "# 第二次虚空拉扯：召唤米迦勒虚影 4（羽翼钉地：拉扯减半 + 外圈爆炸提前 1s 预警）",
        "execute if score #pull_n %s matches 2 if score #m4_done %s matches 0 run function %s/p4/pull/call_m4" % (O, O, B),
    ])
    wr.w("p4/pull/call_m4", [
        "scoreboard players set #m4_done %s 1" % O,
        "function %s/michael/appear {n:4}" % LUF,
    ])
    wr.w("p4/pull/tick", every_n(2, "@s rpg_lub_t") + [
        "# 每 2 刻把玩家往池心拉（米迦勒 4 生效时力度减半）",
        "execute if score @s rpg_lub_t matches 1..100 if score #m4_active %s matches 0 if score #m %s matches 0 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] as @a[distance=2..58,%s] at @s run function %s/p4/pull/drag_full"
        % (O, O, SURV, B),
        "execute if score @s rpg_lub_t matches 1..100 if score #m4_active %s matches 1 if score #m %s matches 0 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] as @a[distance=2..58,%s] at @s run function %s/p4/pull/drag_half"
        % (O, O, SURV, B),
        "# 外圈爆炸预警：普通提前 20 刻（1s），米迦勒 4 提前 40 刻（2s = 提前 1s 标出）",
        "execute if score @s rpg_lub_t matches 5 if score #m4_active %s matches 1 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function %s/p4/pull/mark_wave" % (O, B),
        "execute if score @s rpg_lub_t matches 25 if score #m4_active %s matches 0 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function %s/p4/pull/mark_wave" % (O, B),
        "execute if score @s rpg_lub_t matches 45 if score #m4_active %s matches 1 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function %s/p4/pull/mark_wave" % (O, B),
        "execute if score @s rpg_lub_t matches 65 if score #m4_active %s matches 0 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function %s/p4/pull/mark_wave" % (O, B),
        "# 期间刷不受拉扯的末影螨（每 25 刻 1 只，严格遵守上限 10）",
        "execute if score @s rpg_lub_t matches 25 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~18 ~ ~ run function %s/p4/scatter/one_norm" % B,
        "execute if score @s rpg_lub_t matches 50 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~-18 ~ ~ run function %s/p4/scatter/one_norm" % B,
        "execute if score @s rpg_lub_t matches 75 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~ ~ ~18 run function %s/p4/scatter/one_norm" % B,
        "execute if score @s rpg_lub_t matches 105.. run function %s/p4/pull/end" % B,
    ])
    wr.w("p4/pull/drag_full", [
        "execute facing entity @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] feet run tp @s ^ ^ ^0.24",
    ])
    wr.w("p4/pull/drag_half", [
        "execute facing entity @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] feet run tp @s ^ ^ ^0.12",
    ])
    wr.w("p4/pull/mark_wave", [
        "execute positioned ~20 ~ ~ run function %s/p4/pull/mark_one" % B,
        "execute positioned ~-20 ~ ~ run function %s/p4/pull/mark_one" % B,
        "execute positioned ~ ~ ~20 run function %s/p4/pull/mark_one" % B,
        "execute positioned ~ ~ ~-20 run function %s/p4/pull/mark_one" % B,
    ])
    wr.w("p4/pull/mark_one", [
        "summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.pboom\",\"rpg.lub.pb_new\"]}",
        "execute if score #m4_active %s matches 0 run scoreboard players set @e[tag=rpg.lub.pb_new] rpg_lub_t 20" % O,
        "execute if score #m4_active %s matches 1 run scoreboard players set @e[tag=rpg.lub.pb_new] rpg_lub_t 40" % O,
        "execute as @e[tag=rpg.lub.pb_new,limit=1] at @s run function %s/p4/pull/fx_warn" % B,
        "tag @e[tag=rpg.lub.pb_new] remove rpg.lub.pb_new",
    ])
    wr.w("p4/pull/fx_warn", store_pos_xz() + [
        "data modify storage rpg:lub_m m.r set value 4",
        "execute store result storage rpg:lub_m m.t int 1 run scoreboard players get @s rpg_lub_t",
        "function %s/fx/warn_circle with storage rpg:lub_m m" % LUF,
    ])
    wr.w("p4/pull/boom_tick", [
        "scoreboard players remove @s rpg_lub_t 1",
        "execute if score @s rpg_lub_t matches 1.. run return 0",
    ] + store_pos_xz() + [
        "function %s/fx/pull/boom with storage rpg:lub_m m" % LUF,
        "execute as @a[distance=..4,%s] run function %s/p4/pull/boom_dmg" % (SURV, B),
        "kill @s",
    ])
    wr.w("p4/pull/boom_dmg", [boss_dmg_player(12, "minecraft:magic")])
    wr.w("p4/pull/end", [
        "scoreboard players set #m4_active %s 0" % O,
        "function %s/fx/pull/end" % LUF,
        "function %s/p4/free" % B,
    ])

    # ---- 7) 激光风车（sk=47）：6 块虚空水晶 + 血量越少发数越多（8->16），严格上限 <= 48 发，击中水晶折射
    wr.w("p4/pinwheel/force", [
        "scoreboard players set #pinwheel_cd %s 400" % O,
        "function %s/p4/pinwheel/start" % B,
    ])
    cryst_spawn = [
        "scoreboard players set @s rpg_lub_st 1",
        "scoreboard players set @s rpg_lub_sk 47",
        "scoreboard players set @s rpg_lub_t 0",
        "data merge entity @s {NoAI:1b}",
        _anim("laser_pinwheel"),
        "kill @e[type=minecraft:marker,tag=rpg.lub.crystal]",
        "function %s/fx/pinwheel/crystal_clear" % LUF,
    ]
    for cid in range(1, 7):
        ang = 2.0 * math.pi * (cid - 1) / 6.0
        cx = int(round(16 * math.cos(ang)))
        cz = int(round(16 * math.sin(ang)))
        cryst_spawn.append(
            "execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~%d ~ ~%d run function %s/p4/pinwheel/cryst_%d"
            % (cx, cz, B, cid)
        )
        wr.w("p4/pinwheel/cryst_%d" % cid, [
            "summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.crystal\",\"rpg.lub.cr_new\"]}",
            "scoreboard players set @e[tag=rpg.lub.cr_new] rpg_lub_id %d" % cid,
            "execute as @e[tag=rpg.lub.cr_new,limit=1] at @s run function %s/p4/pinwheel/fx_cryst" % B,
            "tag @e[tag=rpg.lub.cr_new] remove rpg.lub.cr_new",
        ])
    wr.w("p4/pinwheel/start", cryst_spawn)
    wr.w("p4/pinwheel/fx_cryst", store_pos_xz() + [
        "execute store result storage rpg:lub_m m.id int 1 run scoreboard players get @s rpg_lub_id",
        "function %s/fx/pinwheel/crystal with storage rpg:lub_m m" % LUF,
    ])
    wr.w("p4/pinwheel/tick", [
        "execute if score @s rpg_lub_t matches 20 run function %s/p4/pinwheel/fire_volley" % B,
        "execute if score @s rpg_lub_t matches 50 run function %s/p4/pinwheel/fire_volley" % B,
        "execute if score @s rpg_lub_t matches 80 run function %s/p4/pinwheel/fire_volley" % B,
        "execute if score @s rpg_lub_t matches 115.. run function %s/p4/pinwheel/end" % B,
    ])
    # 满血 8 发 → 750 以下 10 发 → 500 以下 12 发 → 250 以下 16 发
    wr.w("p4/pinwheel/fire_volley", [
        "scoreboard players set #vn %s 8" % O,
        "execute if score @s rpg_lub_h matches ..750 run scoreboard players set #vn %s 10" % O,
        "execute if score @s rpg_lub_h matches ..500 run scoreboard players set #vn %s 12" % O,
        "execute if score @s rpg_lub_h matches ..250 run scoreboard players set #vn %s 16" % O,
        "execute store result storage rpg:lub_m m.n int 1 run scoreboard players get #vn %s" % O,
        "function %s/fx/pinwheel/volley with storage rpg:lub_m m" % LUF,
        "execute if score #vn %s matches 8 run return run function %s/p4/pinwheel/ring_8" % (O, B),
        "execute if score #vn %s matches 10 run return run function %s/p4/pinwheel/ring_10" % (O, B),
        "execute if score #vn %s matches 12 run return run function %s/p4/pinwheel/ring_12" % (O, B),
        "function %s/p4/pinwheel/ring_16" % B,
    ])
    for n in (8, 10, 12, 16):
        ring_lines = []
        for k in range(n):
            yaw = (360.0 * k / n) - 180.0
            ring_lines.append("execute positioned ~ ~1.5 ~ rotated %.1f 0 run function %s/p4/pinwheel/spawn_bolt" % (yaw, B))
        wr.w("p4/pinwheel/ring_%d" % n, ring_lines)
    wr.w("p4/pinwheel/spawn_bolt", [
        "# 严格守住能量弹上限 <= 48 颗",
        "execute store result score #nb %s if entity @e[tag=rpg.lub.bolt]" % O,
        "execute if score #nb %s matches %d.. run return 0" % (O, CAP_BOLT),
        "summon minecraft:item_display ~ ~ ~ {Tags:[\"rpg.lub.bolt\",\"rpg.lub.bt_new\"],"
        "item:{id:\"minecraft:amethyst_shard\",count:1},brightness:{sky:15,block:15},teleport_duration:1,view_range:2f,"
        "transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.5f,0.5f,0.5f]}}",
        "execute as @e[tag=rpg.lub.bt_new,limit=1] run tp @s ~ ~ ~ ~ 0",
        "scoreboard players set @e[tag=rpg.lub.bt_new] rpg_lub_t 32",
        "tag @e[tag=rpg.lub.bt_new] remove rpg.lub.bt_new",
    ])
    wr.w("p4/pinwheel/bolt_tick", [
        "scoreboard players remove @s rpg_lub_t 1",
        "execute if score @s rpg_lub_t matches ..0 run return run kill @s",
        "tp @s ^ ^ ^0.9",
        "execute unless block ~ ~ ~ #minecraft:replaceable run return run kill @s",
        "# 命中水晶折射（每颗弹折射一次）",
        "execute unless entity @s[tag=rpg.lub.refr] if entity @e[type=minecraft:marker,tag=rpg.lub.crystal,distance=..1.8] run function %s/p4/pinwheel/refract" % B,
        "# 命中玩家（7 伤）",
        "execute positioned ~ ~-0.8 ~ if entity @a[distance=..1.2,%s] run return run function %s/p4/pinwheel/bolt_hit" % (SURV, B),
    ])
    wr.w("p4/pinwheel/refract", [
        "tag @s add rpg.lub.refr",
        "execute store result entity @s Rotation[0] float 1 run random value -180..179",
        "scoreboard players add @s rpg_lub_t 18",
    ] + store_pos_xyz() + [
        "function %s/fx/pinwheel/refract with storage rpg:lub_m m" % LUF,
    ])
    wr.w("p4/pinwheel/bolt_hit", [
        "execute positioned ~ ~-0.8 ~ as @a[distance=..1.2,%s,limit=1,sort=nearest] run function %s/p4/pinwheel/bolt_dmg" % (SURV, B),
        "kill @s",
    ])
    wr.w("p4/pinwheel/bolt_dmg", [boss_dmg_player(7, "minecraft:magic")])
    wr.w("p4/pinwheel/end", [
        "kill @e[type=minecraft:marker,tag=rpg.lub.crystal]",
        "function %s/fx/pinwheel/crystal_clear" % LUF,
        "function %s/p4/free" % B,
    ])

    # ---- 8) 七罪归一（sk=48，血量 300 触发一次，全程 16 秒 = 320 刻）
    wr.w("p4/sins_one/start", [
        "scoreboard players set #sins_one_done %s 1" % O,
        "scoreboard players set @s rpg_lub_st 1",
        "scoreboard players set @s rpg_lub_sk 48",
        "scoreboard players set @s rpg_lub_t 0",
        "tp @s @e[type=minecraft:marker,tag=rpg.lub.center,limit=1]",
        "data merge entity @s {NoAI:1b}",
        "function %s/vo/say {id:\"L20\"}" % LUF,
    ])
    so_tick = []
    # 柱 2..7 间隔 2s（40 刻），提前 16 刻复燃点亮 + 光链汇向冠冕，到点放弱化罪约（0.5x + 契约联动）
    for idx, lord in enumerate(range(2, 8)):
        t_fire = (idx + 1) * 40      # 40, 80, 120, 160, 200, 240
        t_warn = t_fire - 16         # 24, 64, 104, 144, 184, 224
        so_tick.append("execute if score @s rpg_lub_t matches %d run function %s/p4/sins_one/warn_%d" % (t_warn, B, lord))
        so_tick.append("execute if score @s rpg_lub_t matches %d run function %s/p4/sins_one/fire_%d" % (t_fire, B, lord))
        wr.w("p4/sins_one/warn_%d" % lord, [
            "function %s/pillars/relight {lord:%d}" % (LUF, lord),
            "function %s/fx/sins_one/step {lord:%d}" % (LUF, lord),
        ])
        wr.w("p4/sins_one/fire_%d" % lord, [
            "scoreboard players set #borrow_pct %s 50" % O,
            "scoreboard players set #keep_pos %s 1" % O,
            "scoreboard players set #pick_lord %s %d" % (O, lord),
            "function %s/borrow/dispatch_ult" % B,
            "scoreboard players set #keep_pos %s 0" % O,
            "scoreboard players set #borrow_pct %s 0" % O,
        ])
    # 柱 1（傲慢）收尾：264 刻复燃，280 刻冠冕光爆 + 弱化版万蛇加冕，320 刻结束（共 16 秒）
    so_tick += [
        "execute if score @s rpg_lub_t matches 264 run function %s/p4/sins_one/warn_1" % B,
        "execute if score @s rpg_lub_t matches 280 run function %s/p4/sins_one/fire_1" % B,
        "execute if score @s rpg_lub_t matches 320.. run function %s/p4/free" % B,
    ]
    wr.w("p4/sins_one/warn_1", [
        "function %s/pillars/relight {lord:1}" % LUF,
        "function %s/fx/sins_one/step {lord:1}" % LUF,
    ])
    wr.w("p4/sins_one/fire_1", [
        "function %s/fx/sins_one/burst" % LUF,
        "scoreboard players set #borrow_pct %s 50" % O,
        "function %s/p1/ult/fire" % FIGHT,
        "scoreboard players set #borrow_pct %s 0" % O,
    ])
    wr.w("p4/sins_one/tick", so_tick)

    # ---- 四阶段污染池伤害（每秒 3 伤，按当前 #pool_r = 4..12）+ 子实体调度（at 战场中心）
    pool_dmg_lines = []
    for r in (4, 6, 8, 10, 12):
        pool_dmg_lines.append(
            "execute if score #pool_r %s matches %d as @a[distance=..%d,%s] run function %s/p4/pool/dmg"
            % (O, r, r, SURV, B)
        )
    wr.w("p4/pool/dmg_tick", pool_dmg_lines)
    wr.w("p4/pool/dmg", [boss_dmg_player(3, "minecraft:magic")])

    wr.w("p4/tick_sub", every_n(20, "#tick %s" % O) + [
        "execute if score #m %s matches 0 run function %s/p4/pool/dmg_tick" % (O, B),
        "execute if entity @e[type=minecraft:marker,tag=rpg.lub.vorb,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.vorb] at @s run function %s/p4/spew/orb_tick" % B,
        "execute if entity @e[type=minecraft:marker,tag=rpg.lub.vslug,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.vslug] at @s run function %s/p4/spew/slug_tick" % B,
        "execute if entity @e[type=minecraft:marker,tag=rpg.lub.puddle,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.puddle] at @s run function %s/puddle/tick_one" % B,
        "execute if entity @e[type=minecraft:marker,tag=rpg.lub.pboom,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.pboom] at @s run function %s/p4/pull/boom_tick" % B,
        "execute if entity @e[tag=rpg.lub.bolt,limit=1] as @e[tag=rpg.lub.bolt] at @s run function %s/p4/pinwheel/bolt_tick" % B,
    ])
