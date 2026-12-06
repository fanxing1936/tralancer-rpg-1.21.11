# -*- coding: utf-8 -*-
"""最终 Boss 路西法 · 四阶段终战框架（docs/LUFINAL-AGY-TASKS.md / docs/LUFINAL-SCRIPT.md）。

四阶段独立血池（每段 1000，合计 4000，副手死亡保护防跨段）：
  1. 晨星之蛇（rpg_lub=1）：复用 lucifer_fight/p1 + 蛇之后裔/晨星坠落 + 七罪借权 + 傲慢者的僭越 + 米迦勒 1
  2. 知善恶树（rpg_lub=2）：复用 lucifer_fight + 荆棘/火焰剑 + 毒刺藤阵/低语者/跃叶/腐化种子 + 七罪果 + 米迦勒 2
  3. 撒旦 · 侵染之心（rpg_lub=3，tag=rpg.lu.phase3）：爬行追猎/裂隙伏击/闪现/侵染蔓延/七罪合奏/真实与虚妄/金苹果 + 米迦勒 3
  4. 艾斯卡顿（rpg_lub=4，tag=rpg.lu.phase4）：冲锋/虚空喷吐/末影螨散落与盛宴/虚空池/虚空拉扯/激光风车/七罪归一/狂暴/逆圣化 + 米迦勒 4

所有前端视觉、过场、标题、字幕、配音、七柱环与米迦勒演出均通过 Claude 的 rpg:lufinal/* 挂钩完成；
过场期间（#cut rpg_lufinal != 0）整体暂停战斗逻辑。
"""

import json
import math
import os
import sys

import add_lucifer_boss_art as art
import lucifer_final_borrow as lfb
import lucifer_final_p12 as lfp12
import lucifer_final_p3 as lfp3
import lucifer_final_p4 as lfp4
import lucifer_final_weapon as lfwpn
import rpg_ui_style as ui
from display_mob import hook_tag, wf
from lucifer_final_lib import (
    ARENA, B, BAR_RANGE, CAP_SERVANT, CAST_CD, CAST_RANGE, EMPTY_LIMIT,
    EXTRA_OBJECTIVES, FIGHT, GUARD, LUF, MAX, O, REAL_ANY, REAL_P, STRIDE,
    SURV, UNIT, Writer, every_n,
)

DP = sys.argv[1] if len(sys.argv) > 1 else "../rpg"
FUNC = os.path.join(DP, "data", "rpg", "function")
OUT = os.path.join(FUNC, "lucifer_boss")

STAGES_BAR = {
    # 前两段继续沿用现有位图横幅与唱片机 BGM；三、四段横幅与 BGM 由前端挂钩接管
    1: ("晨星之蛇", 1000, 1, (625, 375), 900, "rpg:bgm.lucifer1", 2177, "green"),
    2: ("知善恶树", 1000, 1, (667, 333), 1200, "rpg:bgm.lucifer2", 1132, "green"),
}


def w(path, lines):
    wf(os.path.join(OUT, *path.split("/")) + ".mcfunction", lines)


def say(text, gloss=False, name=None):
    """〖路西法〗 播报（ART-STYLE.md §12）。"""
    parts = [ui.comp("%s路西法%s" % ui.BRACKETS, ui.pillar_mid(1), True)]
    if gloss:
        parts.append(ui.comp(" " + ui.fraktur("Lucifer"), ui.BROADCAST_GLOSS))
    parts.append(ui.comp(ui.GAP, ui.BROADCAST_BODY))
    if name:
        parts.append(ui.comp(name, ui.BROADCAST_NAME))
    parts.append(ui.comp(text, ui.BROADCAST_BODY))
    return "tellraw @a[distance=..%d] %s" % (BAR_RANGE, ui.row(*parts))


def bar_name(stage, step=art.STEPS):
    """前两段位图血条横幅（add_lucifer_boss_art.py）。"""
    return "bossbar set rpg:lucifer_boss name %s" % json.dumps(
        {"text": art.bar_text(stage, step), "font": art.FONT}, ensure_ascii=True, separators=(",", ":"))


def build_core(wr):
    # ---- load
    load_lines = [
        "scoreboard objectives add %s dummy" % O,
        "scoreboard objectives add rpg_lub_h dummy",
        "scoreboard objectives add rpg_lub_c dummy",
        "scoreboard objectives add rpg_lub_s dummy",
        "scoreboard objectives add rpg_lub_k dummy",
        "scoreboard objectives add rpg_lub_j dummy",
    ] + ["scoreboard objectives add %s %s" % pair for pair in EXTRA_OBJECTIVES] + [
        "execute unless score #cut rpg_lufinal matches -2147483648.. run scoreboard players set #cut rpg_lufinal 0",
        "bossbar add rpg:lucifer_boss \"路西法\"",
        "bossbar set rpg:lucifer_boss color pink",
        "bossbar set rpg:lucifer_boss style notched_10",
        "bossbar set rpg:lucifer_boss visible false",
    ]
    w("load", load_lines)

    # ---- 召唤（手动召唤在当前位置；无底坑献祭走 cut_end A → summon_at_abyss）
    w("summon", [
        "# 在执行位置开战（调试/手动入口）。同一时间只允许一场。",
        "execute if score #fight %s matches 1 run return run tellraw @s %s" % (
            O, ui.row(ui.comp("〖路西法〗", ui.pillar_mid(1), True), ui.comp(ui.GAP, ui.BROADCAST_BODY),
                      ui.comp("已经有一场路西法战；先用 /function %s/clear 清场。" % B, ui.BROADCAST_BODY))),
        "scoreboard players set #abyss_spawn %s 0" % O,
        "function %s/summon_stage1" % B,
    ])
    w("summon_at_abyss", [
        "# 宏参数：x, y, z（来自 storage rpg:abyss center），直接定位坑底正中，不搜索、不强加载区块。",
        "$execute in minecraft:overworld positioned $(x) $(y) $(z) if loaded ~ ~ ~ run function %s/summon_stage1" % B,
    ])
    w("summon_stage1", [
        "kill @e[type=minecraft:marker,tag=rpg.lub.center]",
        "summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.center\"]}",
        "summon minecraft:vindicator ~ ~1 ~ {Tags:[\"rpg.lub\",\"rpg.demon\",\"rpg.lub.new\"],Silent:1b,PersistenceRequired:1b,"
        "CustomName:[{\"text\":\"[最终]\",\"color\":\"%s\",\"bold\":true,\"italic\":false},{\"text\":\"路西法\",\"color\":\"%s\",\"bold\":false,\"italic\":false}],"
        "Health:%df,active_effects:[{id:\"minecraft:invisibility\",duration:-1,amplifier:0,show_particles:0b},{id:\"minecraft:speed\",duration:-1,amplifier:1,show_particles:0b}],"
        "attributes:[{id:\"minecraft:max_health\",base:%df},{id:\"minecraft:attack_damage\",base:11f},{id:\"minecraft:attack_knockback\",base:2f},{id:\"minecraft:armor\",base:8f},"
        "{id:\"minecraft:follow_range\",base:64f},{id:\"minecraft:knockback_resistance\",base:0.5f}],drop_chances:{mainhand:0f,offhand:0f}}"
        % (ui.pillar(1)["lit"], ui.pillar(1)["lit"], MAX, MAX),
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_h %d" % (UNIT, MAX),
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_dm_lord 1" % UNIT,
        "scoreboard players set @e[%s,tag=rpg.lub.new] %s 1" % (UNIT, O),
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_c 0" % UNIT,
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_k 0" % UNIT,
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_b 0" % UNIT,
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_j 0" % UNIT,
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_stag 0" % UNIT,
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_m2 0" % UNIT,
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_dm_cd 60" % UNIT,
        "tag @e[%s,tag=rpg.lub.new] remove rpg.lub.new" % UNIT,
        # 全局状态初始化
        "scoreboard players set #fight %s 1" % O,
        "scoreboard players set #stage %s 1" % O,
        "scoreboard players set #empty %s 0" % O,
        "scoreboard players set #wipe_t %s 0" % O,
        "scoreboard players set #had_player %s 0" % O,
        "scoreboard players set #tick %s 0" % O,
        "scoreboard players set #pc %s 1" % O,
        "scoreboard players set #bag %s 252" % O,
        "scoreboard players set #last_lord %s 0" % O,
        "scoreboard players set #borrow_pct %s 0" % O,
        "scoreboard players set #keep_pos %s 0" % O,
        "scoreboard players set #p1_ult_n %s 0" % O,
        "scoreboard players set #p2_ult_n %s 0" % O,
        "scoreboard players set #m1_done %s 0" % O,
        "scoreboard players set #m2_done %s 0" % O,
        "scoreboard players set #m3_done %s 0" % O,
        "scoreboard players set #m4_done %s 0" % O,
        "scoreboard players set #m4_active %s 0" % O,
        "scoreboard players set #vo_l02 %s 0" % O,
        "scoreboard players set #vo_l04 %s 0" % O,
        "scoreboard players set #vo_l06 %s 0" % O,
        "scoreboard players set #vo_l07 %s 0" % O,
        "scoreboard players set #vo_l08 %s 0" % O,
        "scoreboard players set #vo_l14 %s 0" % O,
        "scoreboard players set #vo_l15 %s 0" % O,
        "scoreboard players set #vo_l16 %s 0" % O,
        "tag @e[%s] remove rpg.lub.part" % REAL_ANY,
        "tag @e[%s] remove rpg.lub.part_init" % REAL_ANY,
        "tag @e[%s] remove rpg.lub.sanct" % REAL_ANY,
        "function %s/vo/reset" % LUF,
        bar_name(1),
        "bossbar set rpg:lucifer_boss max %d" % MAX,
        "bossbar set rpg:lucifer_boss value %d" % MAX,
        "bossbar set rpg:lucifer_boss visible true",
        "function %s/bar/stage {n:1}" % LUF,
        "function %s/music/1" % B,
    ])

    # ---- 每刻入口（无战且无免摔伤倒计时时 2 行即返回）
    w("tick", [
        "execute if score #nf_on %s matches 1 if score #cut rpg_lufinal matches 0 run function %s/nofall/tick" % (O, B),
        "execute unless score #fight %s matches 1 run return 0" % O,
        "# 过场中（#cut rpg_lufinal = 1..4）：战斗逻辑整体暂停，BOSS 无敌不出招，不判失败。",
        "execute unless score #cut rpg_lufinal matches 0 run return run function %s/cut/pause" % B,
        "execute as @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] at @s run function %s/arena" % B,
    ])

    # ---- 献祭后 30 秒无底坑跳坑免摔伤（U05）
    w("nofall/grant", [
        "# as 位于 rpg:abyss 或 rpg:abyss_pit 内的玩家：给予 30 秒免摔伤并播 U05",
        "scoreboard players set @s rpg_lub_nf 600",
        "scoreboard players set #nf_on %s 1" % O,
        "attribute @s minecraft:fall_damage_multiplier modifier remove rpg:lufinal_nofall",
        "attribute @s minecraft:fall_damage_multiplier modifier add rpg:lufinal_nofall -1 add_multiplied_total",
        "function %s/say/u05" % LUF,
    ])
    w("nofall/tick", [
        "scoreboard players set #nf_any %s 0" % O,
        "execute as @e[%s,scores={rpg_lub_nf=1..}] run function %s/nofall/step" % (REAL_ANY, B),
        "execute if score #nf_any %s matches 0 run scoreboard players set #nf_on %s 0" % (O, O),
    ])
    w("nofall/step", [
        "scoreboard players remove @s rpg_lub_nf 1",
        "execute if score @s rpg_lub_nf matches 1.. run return run scoreboard players set #nf_any %s 1" % O,
        "attribute @s minecraft:fall_damage_multiplier modifier remove rpg:lufinal_nofall",
    ])

    # ---- 过场暂停与恢复
    w("cut/pause", [
        "execute as @e[%s,tag=!rpg.lub.paused] run function %s/cut/pause_one" % (UNIT, B),
    ])
    w("cut/pause_one", [
        "tag @s add rpg.lub.paused",
        "execute if data entity @s {NoAI:1b} run tag @s add rpg.lub.was_noai",
        "execute if data entity @s {Invulnerable:1b} run tag @s add rpg.lub.was_inv",
        "data merge entity @s {Invulnerable:1b,NoAI:1b}",
    ])
    w("cut/resume_one", [
        "tag @s remove rpg.lub.paused",
        "execute unless entity @s[tag=rpg.lub.was_noai] run data merge entity @s {NoAI:0b}",
        "execute unless entity @s[tag=rpg.lub.was_inv] run data merge entity @s {Invulnerable:0b}",
        "tag @s remove rpg.lub.was_noai",
        "tag @s remove rpg.lub.was_inv",
    ])

    # ---- 战场每刻（as/at rpg.lub.center）
    w("arena", [
        "scoreboard players add #tick %s 1" % O,
        "# 等待过场 B/C/D 回调期间（#stage = 20/30/40）不做实体检查或判负",
        "execute if score #stage %s matches 20..40 run return 0" % O,
        "# 统计坑底平地（半径 60 格）内的真玩家人数（严格排除友军与旁观/创造）",
        "execute as @e[%s,distance=..%d] run function %s/part/mark" % (REAL_P, ARENA, B),
        "execute store result score #pc %s if entity @e[%s,distance=..%d]" % (O, REAL_P, ARENA),
        "execute if score #pc %s matches 1.. run scoreboard players set #empty %s 0" % (O, O),
        "execute if score #pc %s matches 1.. run scoreboard players set #wipe_t %s 0" % (O, O),
        "execute if score #pc %s matches 0 run function %s/arena_empty" % (O, B),
        "execute unless score #fight %s matches 1 run return 0" % O,
        "# 玩家状态推进（金苹果、虚空触印、低语者定身、伤害倍率结算）",
        "execute as @e[%s,distance=..%d] run function %s/player_tick" % (REAL_ANY, BAR_RANGE, B),
        "# 检查载体是否存在",
        "execute unless entity @e[%s,distance=..%d] run return run function %s/lost_unit" % (UNIT, ARENA * 3, B),
        "bossbar set rpg:lucifer_boss players @a[distance=..%d]" % BAR_RANGE,
        "execute as @e[%s,distance=..%d] at @s run function %s/unit" % (UNIT, ARENA * 3, B),
        "# 分阶段子实体推进（防在 stage/end 切段后仍跑旧段子实体）",
        "execute if score #stage %s matches 2 run function %s/p2/tick_sub" % (O, B),
        "execute if score #stage %s matches 3 run function %s/p3/tick_sub" % (O, B),
        "execute if score #stage %s matches 4 run function %s/p4/tick_sub" % (O, B),
        "execute if score #stage %s matches 1..2 run function %s/music/tick" % (O, B),
    ])
    w("part/mark", [
        "scoreboard players set #had_player %s 1" % O,
        "tag @s add rpg.lub.part",
        "execute unless entity @s[tag=rpg.lub.part_init] run scoreboard players set @s rpg_lub_dead 0",
        "execute unless entity @s[tag=rpg.lub.part_init] run scoreboard players operation @s rpg_lub_dd0 = @s rpg_lub_dd",
        "tag @s add rpg.lub.part_init",
    ])
    w("arena_empty", [
        "scoreboard players add #empty %s 1" % O,
        "execute if score #empty %s matches %d.. run return run function %s/lose" % (O, EMPTY_LIMIT, B),
        "# 全员阵亡判定：曾有人参战、场内已无活人、且所有参战者均有阵亡计数",
        "execute unless score #had_player %s matches 1 run return 0" % O,
        "execute store result score #alive_p %s if entity @e[%s,tag=rpg.lub.part,scores={rpg_lub_dead=0}]" % (O, REAL_ANY),
        "execute if score #alive_p %s matches 0 run scoreboard players add #wipe_t %s 1" % (O, O),
        "execute if score #wipe_t %s matches 60.. run function %s/lose" % (O, B),
    ])
    w("player_tick", [
        "execute if entity @s[tag=rpg.lub.pend] run function %s/hit/settle" % B,
        "scoreboard players operation @s rpg_lub_dd0 = @s rpg_lub_dd",
        "execute if score @s rpg_lub_ap matches 1.. run scoreboard players remove @s rpg_lub_ap 1",
        "execute if score @s rpg_lub_vm matches 1.. run scoreboard players remove @s rpg_lub_vm 1",
        "execute if score @s rpg_lub_ent matches 1.. run function %s/entangle_tick" % B,
    ])
    w("entangle_tick", [
        "scoreboard players remove @s rpg_lub_ent 1",
        "execute if score @s rpg_lub_ent matches 1.. run return 0",
        "tag @s remove rpg.lub.entangled",
        "attribute @s minecraft:movement_speed modifier remove rpg:luf_entangle",
    ])

    w("lost_unit", [
        "# 载体意外消失（如被一击打穿死亡保护）：按当前阶段推进切段或结算",
        "execute if score #stage %s matches 20..40 run return 0" % O,
        "execute if score #stage %s matches 4 run return run function %s/stage/end4_lost" % (O, B),
        "execute if score #stage %s matches 3 run return run function %s/stage/end3_lost" % (O, B),
        "execute if score #stage %s matches 2 run return run function %s/stage/end2_lost" % (O, B),
        "function %s/clear" % B,
    ])

    # ---- 载体每刻（as/at BOSS）
    w("unit", [
        "execute if entity @s[tag=rpg.lub.paused] run function %s/cut/resume_one" % B,
        "execute if entity @s[tag=!rpg.lub.hp] run return run function %s/hp_init" % B,
        # 2026-12-06（用户：BOSS 还是会被直接打死）：保命物只挡一次、血量 4 刻才读一次，
        # 保命物刚用掉的那几刻里再挨一下就真死了。改成每刻补保命物、每刻读血量。
        "execute unless items entity @s weapon.offhand minecraft:paper[minecraft:death_protection] run item replace entity @s weapon.offhand with %s" % GUARD,
        "function %s/read_hp" % B,
        # 阶段底线检查（1..4 段）
        "execute if score @s %s matches 1 if score @s rpg_lub_h matches ..1 run return run function %s/stage/end1" % (O, B),
        "execute if score @s %s matches 2 if score @s rpg_lub_h matches ..1 run return run function %s/stage/end2" % (O, B),
        "execute if score @s %s matches 3 if score @s rpg_lub_h matches ..1 run return run function %s/stage/end3" % (O, B),
        "execute if score @s %s matches 4 if score @s rpg_lub_h matches ..1 run return run function %s/stage/end4" % (O, B),
        # 三四阶段走各自的状态机
        "execute if score @s %s matches 3 run return run function %s/p3/tick" % (O, B),
        "execute if score @s %s matches 4 run return run function %s/p4/tick" % (O, B),
        # 一阶段血量 500：傲慢者的僭越（仅一次，不打断正在放的万蛇加冕）
        "execute if score @s %s matches 1 if score @s rpg_lub_h matches ..500 unless entity @s[tag=rpg.lub.throne_done] unless score @s rpg_l2_sk matches 16 run return run function %s/p1/throne/start"
        % (O, B),
        # 二阶段打掉罪果的 2 秒硬直
        "execute if score @s %s matches 2 if score @s rpg_lub_stag matches 1.. run return run function %s/p2/stag_tick" % (O, B),
        # 二阶段米迦勒 2 劈开树干的 6 秒花心破绽
        "execute if score @s %s matches 2 if score @s rpg_lub_m2 matches 1.. run return run function %s/p2/m2_tick" % (O, B),
        "function %s/tick" % FIGHT,
        "scoreboard players add @s rpg_lub_c 1",
        "function %s/schedule" % B,
    ])
    w("p2/stag_tick", [
        "scoreboard players remove @s rpg_lub_stag 1",
        "execute if score @s rpg_lub_stag matches ..0 run function %s/free" % FIGHT,
    ])
    w("p2/m2_tick", [
        "scoreboard players remove @s rpg_lub_m2 1",
        "execute if score @s rpg_lub_m2 matches ..0 run function %s/p2/m2_end" % B,
    ])
    w("p2/m2_end", [
        "tag @s remove rpg.lub.m2_open",
        "attribute @s minecraft:armor modifier remove rpg:lu2f_open",
        "function %s/free" % FIGHT,
    ])

    w("hp_init", [
        "tag @s add rpg.lub.hp",
        "function %s/refill" % B,
    ])
    w("refill", [
        "attribute @s minecraft:max_health base set %d" % MAX,
        "data merge entity @s {Health:%df}" % MAX,
        "scoreboard players set @s rpg_lub_v %d" % (MAX * 10),
        "scoreboard players set @s rpg_lub_h %d" % MAX,
        "item replace entity @s weapon.offhand with %s" % GUARD,
    ])
    # 2026-12-06（用户：BOSS 还是会被直接打死 →「做个虚拟血池，和达阿特一样」）：
    # 载体的真血每刻补满，掉了多少就从虚拟血池 rpg_lub_v（0.1 血）里扣；增伤、减伤退还、米迦勒重击、末影螨回血
    # 这些直接改 Health 的地方照旧，差值都会在这里结算。换段与血条只看虚拟血池，载体本身打不死。
    w("read_hp", [
        "# 老存档里正打着的载体还没有虚拟血池：按当前真血起算",
        "execute unless score @s rpg_lub_v matches -2147483648.. store result score @s rpg_lub_v run data get entity @s Health 10",
        "execute store result score #r %s run data get entity @s Health 10" % O,
        "scoreboard players set #l %s %d" % (O, MAX * 10),
        "scoreboard players operation #l %s -= #r %s" % (O, O),
        "scoreboard players operation @s rpg_lub_v -= #l %s" % O,
        "execute unless score #l %s matches 0 run data merge entity @s {Health:%df}" % (O, MAX),
        "execute if score @s rpg_lub_v matches %d.. run scoreboard players set @s rpg_lub_v %d" % (MAX * 10 + 1, MAX * 10),
        "scoreboard players operation @s rpg_lub_h = @s rpg_lub_v",
        "scoreboard players set #k %s 10" % O,
        "scoreboard players operation @s rpg_lub_h /= #k %s" % O,
        "function %s/bar" % B,
    ])
    w("bar", [
        "scoreboard players operation #v %s = @s rpg_lub_h" % O,
        "execute if score #v %s matches ..-1 run scoreboard players set #v %s 0" % (O, O),
        "execute store result bossbar rpg:lucifer_boss value run scoreboard players get #v %s" % O,
        "# 前两段更新位图横幅分档（每 50 血一档）；三、四段由前端 rpg:lufinal/bar/stage 管横幅",
        "execute if score @s %s matches 3.. run return 0" % O,
        "scoreboard players operation #s %s = #v %s" % (O, O),
        "scoreboard players add #s %s 49" % O,
        "scoreboard players set #k %s %d" % (O, MAX // art.STEPS),
        "scoreboard players operation #s %s /= #k %s" % (O, O),
        "execute if score #s %s matches %d.. run scoreboard players set #s %s %d" % (O, art.STEPS + 1, O, art.STEPS),
        "execute unless score #s %s = @s rpg_lub_s run function %s/bar_name" % (O, B),
    ])
    names = ["scoreboard players operation @s rpg_lub_s = #s %s" % O]
    for s in STAGES_BAR:
        names += ["execute if score @s %s matches %d if score #s %s matches %d run return run %s" % (O, s, O, k, bar_name(s, k))
                  for k in range(art.STEPS + 1)]
    w("bar_name", names)

    # ---- 一、二阶段出招调度
    w("schedule", [
        "execute unless score @s rpg_l2_st matches 2 run return 0",
        "execute if entity @s[tag=rpg.lu2f.morph] run return 0",
        "scoreboard players add @s rpg_dm_cd 0",
        "execute if score @s rpg_dm_cd matches 1.. run return run scoreboard players remove @s rpg_dm_cd 1",
        "execute if entity @a[distance=..%d,%s] run function %s/cast" % (CAST_RANGE, SURV, B),
    ])
    cast = ["scoreboard players set @s rpg_dm_cd %d" % CAST_CD, "scoreboard players set #ult %s 0" % O]
    for s, (_name, _hp, floor, ults, clock, *_r) in STAGES_BAR.items():
        for i, line in enumerate(ults, 1):
            cast.append("execute if score @s %s matches %d if score @s rpg_lub_h matches ..%d unless entity @s[tag=rpg.lub.u%d] run scoreboard players set #ult %s %d"
                        % (O, s, floor + line, i, O, i))
        cast.append("execute if score @s %s matches %d if score #ult %s matches 0 if score @s rpg_lub_c matches %d.. run scoreboard players set #ult %s 9"
                    % (O, s, O, clock, O))
    cast += [
        "execute if score #ult %s matches 1.. run return run function %s/ult" % (O, B),
        "# 一阶段：每第 4 次出招改为七罪借权",
        "execute if score @s %s matches 1 run scoreboard players add @s rpg_lub_b 1" % O,
        "execute if score @s %s matches 1 if score @s rpg_lub_b matches 4.. run return run function %s/p1/borrow/start" % (O, B),
        "# 一、二阶段：每 3 次出招一次最终 Boss 独有/新招",
        "scoreboard players add @s rpg_lub_k 1",
        "execute if score @s %s matches 2 if score @s rpg_lub_k matches 2 run return run function %s/p2/new/pick" % (O, B),
        "execute if score @s rpg_lub_k matches 3.. run return run function %s/fs/pick" % B,
        "tag @s add rpg.dm.cast",
        "execute if entity @s[tag=rpg.lu.phase2] run function %s/cast" % FIGHT,
        "execute unless entity @s[tag=rpg.lu.phase2] run function %s/p1/cast" % FIGHT,
        "tag @s remove rpg.dm.cast",
    ]
    w("cast", cast)
    w("ult", [
        "execute if score #ult %s matches 1 run tag @s add rpg.lub.u1" % O,
        "execute if score #ult %s matches 2 run tag @s add rpg.lub.u2" % O,
        "scoreboard players set @s rpg_lub_c 0",
        "scoreboard players set @s rpg_dm_cd %d" % CAST_CD,
        "execute if entity @s[tag=rpg.lu.phase2] run return run function %s/ult_p2" % B,
        "# 一阶段万蛇加冕：首次播 L04；第二次（血量 375）唤出米迦勒虚影 1（本次大招伤害 -50%）",
        "scoreboard players add #p1_ult_n %s 1" % O,
        "function %s/vo/l04" % B,
        "execute if score #m1_done %s matches 0 if score #p1_ult_n %s matches 2 run function %s/michael/call1" % (O, O, B),
        "execute if score #m1_done %s matches 0 if score #ult %s matches 2 run function %s/michael/call1" % (O, O, B),
        "function %s/p1/ult/warn" % FIGHT,
    ])
    w("ult_p2", [
        "# 二阶段失乐园：首次播 L08；第二次（血量 333）放完时唤出米迦勒虚影 2",
        "scoreboard players add #p2_ult_n %s 1" % O,
        "function %s/vo/l08" % B,
        "execute if score #m2_done %s matches 0 if score #p2_ult_n %s matches 2 run function %s/michael/mark2" % (O, O, B),
        "execute if score #m2_done %s matches 0 if score #ult %s matches 2 run function %s/michael/mark2" % (O, O, B),
        "function %s/ult/warn" % FIGHT,
    ])
    w("michael/call1", [
        "scoreboard players set #m1_done %s 1" % O,
        "function %s/michael/appear {n:1}" % LUF,
    ])
    w("michael/mark2", [
        "scoreboard players set #m2_done %s 1" % O,
        "tag @s add rpg.lub.m2_pend",
    ])

    # ---- 统一伤害结算系统（多人减伤 + 易伤破绽 + 金苹果 + 逆圣化 + 虚空触印）
    wr.wj("data/rpg/advancement/lucifer_boss/hit_boss.json", {
        "criteria": {
            "hit": {
                "trigger": "minecraft:player_hurt_entity",
                "conditions": {
                    "entity": [{
                        "condition": "minecraft:entity_properties",
                        "entity": "this",
                        "predicate": {"type": "minecraft:vindicator", "nbt": "{Tags:[\"rpg.lub\"]}"},
                    }]
                },
            }
        },
        "rewards": {"function": "%s/hit/player" % B},
    })
    w("hit/player", [
        "# 玩家打中路西法终战载体（as 玩家）：合成多人减伤 × 破绽易伤 × 玩家增益，下一刻按 damage_dealt 增量结算。",
        "advancement revoke @s only rpg:lucifer_boss/hit_boss",
        "scoreboard players set #mult %s 100" % O,
        "# 1) 多人减伤：每多 1 名玩家 -10%，最多 -40%（2人90 / 3人80 / 4人70 / 5+人60）",
        "execute if score #pc %s matches 2 run scoreboard players set #mult %s 90" % (O, O),
        "execute if score #pc %s matches 3 run scoreboard players set #mult %s 80" % (O, O),
        "execute if score #pc %s matches 4 run scoreboard players set #mult %s 70" % (O, O),
        "execute if score #pc %s matches 5.. run scoreboard players set #mult %s 60" % (O, O),
        "# 2) BOSS 破绽窗口",
        "execute if entity @e[%s,tag=rpg.lub.throne,limit=1] run function %s/hit/mul_150" % (UNIT, B),
        "execute if entity @e[%s,tag=rpg.lub.m2_open,limit=1] run function %s/hit/mul_150" % (UNIT, B),
        "execute if entity @e[%s,tag=rpg.lub.digest,limit=1] run function %s/hit/mul_200" % (UNIT, B),
        "# 3) 玩家增益：金苹果 +40%，逆圣化 +30%",
        "execute if score @s rpg_lub_ap matches 1.. run function %s/hit/mul_140" % B,
        "execute if entity @s[tag=rpg.lub.sanct] run function %s/hit/mul_130" % B,
        "scoreboard players operation @s rpg_lub_v = #mult %s" % O,
        "execute unless score @s rpg_lub_v matches 100 run tag @s add rpg.lub.pend",
    ])
    for pct in (130, 140, 150, 200):
        w("hit/mul_%d" % pct, [
            "scoreboard players set #k %s %d" % (O, pct),
            "scoreboard players operation #mult %s *= #k %s" % (O, O),
            "scoreboard players set #k %s 100" % O,
            "scoreboard players operation #mult %s /= #k %s" % (O, O),
        ])
    w("hit/settle", [
        "tag @s remove rpg.lub.pend",
        "scoreboard players operation #dd %s = @s rpg_lub_dd" % O,
        "scoreboard players operation #dd %s -= @s rpg_lub_dd0" % O,
        "execute if score #dd %s matches ..0 run return 0" % O,
        "scoreboard players operation #v %s = @s rpg_lub_v" % O,
        "execute if score #v %s matches ..99 as @e[%s,limit=1] run return run function %s/hit/refund" % (O, UNIT, B),
        "execute if score #v %s matches 101.. as @e[%s,limit=1] run function %s/hit/extra" % (O, UNIT, B),
    ])
    w("hit/refund", [
        "# 退回减伤部分：#dd * (100 - #v) / 100（单位 0.1 血）",
        "scoreboard players set #r %s 100" % O,
        "scoreboard players operation #r %s -= #v %s" % (O, O),
        "scoreboard players operation #dd %s *= #r %s" % (O, O),
        "scoreboard players set #k %s 100" % O,
        "scoreboard players operation #dd %s /= #k %s" % (O, O),
        "execute store result score #h %s run data get entity @s Health 10" % O,
        "scoreboard players operation #h %s += #dd %s" % (O, O),
        "execute if score #h %s matches %d.. run scoreboard players set #h %s %d" % (O, MAX * 10, O, MAX * 10),
        "execute store result entity @s Health float 0.1 run scoreboard players get #h %s" % O,
    ])
    w("hit/extra", [
        "# 补扣易伤/增伤部分：#dd * (#v - 100) / 100（钳制 >= 1.0 血，不跨段）",
        "scoreboard players operation #r %s = #v %s" % (O, O),
        "scoreboard players remove #r %s 100" % O,
        "scoreboard players operation #dd %s *= #r %s" % (O, O),
        "scoreboard players set #k %s 100" % O,
        "scoreboard players operation #dd %s /= #k %s" % (O, O),
        "execute store result score #h %s run data get entity @s Health 10" % O,
        "scoreboard players operation #h %s -= #dd %s" % (O, O),
        "execute if score #h %s matches ..10 run scoreboard players set #h %s 10" % (O, O),
        "execute store result entity @s Health float 0.1 run scoreboard players get #h %s" % O,
    ])
    w("hit/deal", [
        "# BOSS/召唤物对玩家造成伤害（宏参数 a, t）：自动结算四阶段虚空触印 +25%（逆圣化免疫触印）。",
        "$scoreboard players set #bd %s $(a)" % O,
        "scoreboard players set #k %s 10" % O,
        "scoreboard players operation #bd %s *= #k %s" % (O, O),
        "execute if score @s rpg_lub_vm matches 1.. unless entity @s[tag=rpg.lub.sanct] run function %s/borrow/vm_mul" % B,
        "scoreboard players operation #bi %s = #bd %s" % (O, O),
        "scoreboard players set #k %s 10" % O,
        "scoreboard players operation #bi %s /= #k %s" % (O, O),
        "scoreboard players operation #bf %s = #bd %s" % (O, O),
        "scoreboard players operation #bf %s %%= #k %s" % (O, O),
        "execute store result storage rpg:lub_m bd.i int 1 run scoreboard players get #bi %s" % O,
        "execute store result storage rpg:lub_m bd.f int 1 run scoreboard players get #bf %s" % O,
        "$data modify storage rpg:lub_m bd.t set value \"$(t)\"",
        "function %s/hit/deal_apply with storage rpg:lub_m bd" % B,
    ])
    w("hit/deal_apply", [
        "$damage @s $(i).$(f) $(t) by @e[%s,limit=1]" % UNIT,
    ])

    # ---- 四阶段切换
    w("stage/end1", [
        "# 一 → 二阶段（蛇 → 知善恶树）：走原有变身演出 + L06，变身结束结出六颗罪果。",
        "function %s/refill" % B,
        "tag @s remove rpg.lub.throne",
        "tag @s remove rpg.lub.m1_shield",
        "scoreboard players set @s %s 2" % O,
        "scoreboard players set #stage %s 2" % O,
        "tag @s remove rpg.lub.u1",
        "tag @s remove rpg.lub.u2",
        "scoreboard players set @s rpg_lub_c 0",
        "scoreboard players set @s rpg_lub_k 0",
        "scoreboard players set @s rpg_lub_b 0",
        "tag @s add rpg.lub",
        "function %s/morph/start" % FIGHT,
        "function %s/vo/l06" % B,
        bar_name(2),
        "bossbar set rpg:lucifer_boss max %d" % MAX,
        "bossbar set rpg:lucifer_boss value %d" % MAX,
        "function %s/bar/stage {n:2}" % LUF,
        "function %s/music/2" % B,
        say("晨星落了下来，落回那棵树上。", gloss=True, name="第二阶段 · "),
    ])
    w("stage/end2", [
        "# 二 → 三阶段：不倒下，清理树与二阶段召唤/罪果，调过场 B（光柱三变），在 cut_end B 生成撒旦。",
        "function %s/cancel" % FIGHT,
        "function %s/stage/end2_lost" % B,
    ])
    w("stage/end2_lost", [
        "function %s/clear_stage2_subs" % B,
        "execute as @e[%s] run function %s/clear_unit" % (UNIT, B),
        "scoreboard players set #stage %s 20" % O,
        "bossbar set rpg:lucifer_boss value 0",
    ] + ["stopsound @a record %s" % m for m in sorted({v[5] for v in STAGES_BAR.values()})] + [
        "function %s/cut/play {id:\"B\"}" % LUF,
    ])
    w("stage/end3", [
        "# 三 → 四阶段：清理撒旦与三阶段裂隙/分身/金苹果，调过场 C（达阿思），在 cut_end C 生成艾斯卡顿。",
        "function %s/stage/end3_lost" % B,
    ])
    w("stage/end3_lost", [
        "function %s/clear_stage3_subs" % B,
        "execute as @e[%s] run function %s/clear_unit" % (UNIT, B),
        "execute as @e[tag=rpg.lub.rig] run function %s/clear_unit" % B,
        "scoreboard players set #stage %s 30" % O,
        "bossbar set rpg:lucifer_boss value 0",
        "function %s/cut/play {id:\"C\"}" % LUF,
    ])
    w("stage/end4", [
        "# 四阶段血空 → 击杀演出：清理四阶段弹体/水晶/召唤物，调过场 D（脊骨天降），在 cut_end D 发奖励。",
        "function %s/stage/end4_lost" % B,
    ])
    w("stage/end4_lost", [
        "function %s/clear_stage4_subs" % B,
        "execute as @e[%s] run function %s/clear_unit" % (UNIT, B),
        "execute as @e[tag=rpg.lub.rig] run function %s/clear_unit" % B,
        "scoreboard players set #stage %s 40" % O,
        "bossbar set rpg:lucifer_boss value 0",
        "function %s/cut/play {id:\"D\"}" % LUF,
    ])

    # ---- 前端回调挂钩：#rpg:lufinal/cut_end 与 #rpg:lufinal/michael_hit
    wr.hook_rpg_tag("lufinal/cut_end", "%s/cut/on_end" % B)
    wr.hook_rpg_tag("lufinal/michael_hit", "%s/michael/on_hit" % B)

    w("cut/on_end", [
        "execute if data storage rpg:lufinal {last_cut:\"A\"} run return run function %s/cut/end_a" % B,
        "execute if data storage rpg:lufinal {last_cut:\"B\"} run return run function %s/cut/end_b" % B,
        "execute if data storage rpg:lufinal {last_cut:\"C\"} run return run function %s/cut/end_c" % B,
        "execute if data storage rpg:lufinal {last_cut:\"D\"} run return run function %s/cut/end_d" % B,
    ])
    w("cut/end_a", [
        "# 过场 A 结束：若来自无底坑献祭则在 storage rpg:abyss center 生成一阶段，否则在当前位置生成。",
        "execute if score #abyss_spawn %s matches 1 run function %s/summon_at_abyss with storage rpg:abyss center" % (O, B),
        "execute unless score #abyss_spawn %s matches 1 run function %s/summon_stage1" % (O, B),
        "scoreboard players set #abyss_spawn %s 0" % O,
        "# 若由首领调度（献祭）开启，补跑 bossgen 的 post_spawn（见闻录首遇与标记）",
        "execute if score #nat_lucifer rpg_bg matches 1 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:bossgen/b/lucifer/post_spawn",
    ])
    w("cut/end_b", [
        "execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function %s/stage/begin3" % B,
    ])
    w("cut/end_c", [
        "execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function %s/stage/begin4" % B,
    ])
    w("cut/end_d", [
        "function %s/victory" % B,
    ])

    w("michael/on_hit", [
        "execute store result score #mh %s run data get storage rpg:lufinal michael 1" % O,
        "execute if score #mh %s matches 1 run return run function %s/michael/hit1" % (O, B),
        "execute if score #mh %s matches 2 run return run function %s/michael/hit2" % (O, B),
        "execute if score #mh %s matches 3 run return run function %s/michael/hit3" % (O, B),
        "execute if score #mh %s matches 4 run return run function %s/michael/hit4" % (O, B),
    ])
    w("michael/hit1", [
        "# 米迦勒 1：护住全场，本次万蛇加冕伤害 -50%",
        "tag @e[%s] add rpg.lub.m1_shield" % UNIT,
    ])
    w("michael/hit2", [
        "# 米迦勒 2：斩断藤蔓 + 劈开树干，花心露出 6 秒（受到伤害 x1.5）",
        "execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] as @e[%s,distance=..%d] run function %s/michael/free_player" % (REAL_ANY, BAR_RANGE, B),
        "execute as @e[%s,limit=1] run function %s/michael/open_tree" % (UNIT, B),
    ])
    w("michael/free_player", [
        "scoreboard players set @s rpg_lub_ent 0",
        "tag @s remove rpg.lub.entangled",
        "attribute @s minecraft:movement_speed modifier remove rpg:luf_entangle",
        "effect clear @s minecraft:slowness",
        "effect clear @s minecraft:levitation",
    ])
    w("michael/open_tree", [
        "function %s/cancel" % FIGHT,
        "tag @s add rpg.lub.m2_open",
        "scoreboard players set @s rpg_lub_m2 120",
        "function %s/hold" % FIGHT,
        "attribute @s minecraft:armor modifier remove rpg:lu2f_open",
        "attribute @s minecraft:armor modifier add rpg:lu2f_open -1 add_multiplied_total",
        "function rpg:lucifer_p2/play/jungleabomination_vulnerablefall",
    ])
    w("michael/hit3", [
        "# 米迦勒 3：打断三阶段七罪合奏第二段，并直接对撒旦造成 60 点伤害",
        "scoreboard players set #m3_cancel %s 1" % O,
        "execute as @e[%s,limit=1] run function %s/michael/smite_satan" % (UNIT, B),
    ])
    w("michael/smite_satan", [
        "execute store result score #h %s run data get entity @s Health 10" % O,
        "scoreboard players remove #h %s 600" % O,
        "execute if score #h %s matches ..10 run scoreboard players set #h %s 10" % (O, O),
        "execute store result entity @s Health float 0.1 run scoreboard players get #h %s" % O,
        "execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:satan_heart/anim/stagger",
        "function %s/read_hp" % B,
    ])
    w("michael/hit4", [
        "# 米迦勒 4：羽翼钉地，四阶段第二次虚空拉扯力度减半、外圈爆炸提前 1 秒标出",
        "scoreboard players set #m4_active %s 1" % O,
    ])

    # ---- 分段子实体清理与总清场
    w("clear_stage2_subs", [
        "execute as @e[tag=rpg.lub.unit] run function %s/clear_unit" % B,
        "execute as @e[tag=rpg.lub.fly] run function %s/clear_unit" % B,
        "execute as @e[tag=rpg.lub.mob] run function %s/clear_unit" % B,
        "execute as @e[type=minecraft:armor_stand,tag=rpg.lub.qv_root] run function rpg:lucifer_vine/clear",
        "execute as @e[tag=rpg.lub.qvine] run function %s/clear_unit" % B,
        "execute as @e[tag=rpg.lub.w_rig] run function %s/clear_unit" % B,
        "execute as @e[tag=rpg.lub.whisp] run function %s/clear_unit" % B,
        "execute as @e[tag=rpg.lub.l_rig] run function %s/clear_unit" % B,
        "execute as @e[tag=rpg.lub.leap] run function %s/clear_unit" % B,
        "execute as @e[tag=rpg.lub.fruit_hit] run function %s/clear_unit" % B,
        "kill @e[type=minecraft:marker,tag=rpg.lub.star]",
        "kill @e[type=minecraft:marker,tag=rpg.lub.quill]",
        "kill @e[type=minecraft:marker,tag=rpg.lub.seed]",
        "kill @e[type=minecraft:marker,tag=rpg.lub.cloud]",
        "kill @e[type=minecraft:marker,tag=rpg.lub.fdrop]",
        "kill @e[tag=rpg.lub.sword]",
        "kill @e[type=minecraft:marker,tag=rpg.lub.thorn]",
        "scoreboard players set #ripe_lord %s 0" % O,
        "scoreboard players set #ripe_t %s 0" % O,
        "function %s/fruit/clear" % LUF,
        "function %s/pillars/clear" % LUF,
    ])
    w("clear_stage3_subs", [
        "execute as @e[tag=rpg.lub.unit] run function %s/clear_unit" % B,
        "execute as @e[tag=rpg.lub.fly] run function %s/clear_unit" % B,
        "execute as @e[tag=rpg.lub.mite] run function %s/clear_unit" % B,
        "execute as @e[type=minecraft:marker,tag=rpg.lub.rift_mk] run function %s/p3/rift/close_mk" % B,
        "execute as @e[tag=rpg.lub.rift] run function %s/clear_unit" % B,
        "function %s/p3/truth/clear_clones" % B,
        "kill @e[type=minecraft:marker,tag=rpg.lub.trail]",
        "kill @e[type=minecraft:marker,tag=rpg.lub.btgt]",
        "kill @e[type=minecraft:marker,tag=rpg.lub.corrupt_c]",
        "kill @e[type=minecraft:marker,tag=rpg.lub.apple]",
        "kill @e[type=minecraft:item,tag=rpg.lub.apple_it]",
        "function %s/fx/corrupt/end" % LUF,
        "function %s/fx/digest/off" % LUF,
        "function %s/fx/shadow_off" % LUF,
        "function %s/pillars/clear" % LUF,
    ])
    w("clear_stage4_subs", [
        "execute as @e[tag=rpg.lub.unit] run function %s/clear_unit" % B,
        "execute as @e[tag=rpg.lub.fly] run function %s/clear_unit" % B,
        "execute as @e[tag=rpg.lub.mite] run function %s/clear_unit" % B,
        "kill @e[type=minecraft:marker,tag=rpg.lub.vorb]",
        "kill @e[type=minecraft:marker,tag=rpg.lub.vslug]",
        "kill @e[type=minecraft:marker,tag=rpg.lub.pboom]",
        "kill @e[type=minecraft:marker,tag=rpg.lub.crystal]",
        "kill @e[tag=rpg.lub.bolt]",
        "execute as @e[type=minecraft:marker,tag=rpg.lub.puddle] run function %s/puddle/clear_one" % B,
        "function %s/fx/pull/end" % LUF,
        "function %s/fx/pinwheel/crystal_clear" % LUF,
        "function %s/pillars/clear" % LUF,
    ])

    # ---- 胜利、失败、总清场（保留 add_sephira / add_forge / add_bossgen 挂接锚点）
    w("victory", [
        "execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run scoreboard players set @a[distance=..%d] rpg_taint 0" % BAR_RANGE,
        "function %s/clear" % B,
    ])
    w("lose", [
        "execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run %s" % say("没有人留下来看晨星。").replace(
            "tellraw @a[distance=..%d]" % BAR_RANGE, "tellraw @a[distance=..%d]" % (BAR_RANGE * 2)),
        "function %s/clear" % B,
    ])
    w("clear", [
        "function %s/clear_stage2_subs" % B,
        "function %s/clear_stage3_subs" % B,
        "function %s/clear_stage4_subs" % B,
        "execute as @e[%s] run function %s/clear_unit" % (UNIT, B),
        "execute as @e[tag=rpg.lub.rig] run function %s/clear_unit" % B,
        "execute as @e[tag=rpg.lub.unit] run function %s/clear_unit" % B,
        "execute as @e[tag=rpg.lub.fly] run function %s/clear_unit" % B,
        "execute as @e[tag=rpg.lub.mite] run function %s/clear_unit" % B,
        "execute as @e[tag=rpg.lub.mob] run function %s/clear_unit" % B,
        "kill @e[type=minecraft:marker,tag=rpg.lub.star]",
        "kill @e[type=minecraft:marker,tag=rpg.lub.savepos]",
        "kill @e[type=minecraft:marker,tag=rpg.lub.center]",
        "function %s/pillars/clear" % LUF,
        # 清理玩家战斗临时状态
        "execute as @e[%s] run function %s/clear_player" % (REAL_ANY, B),
        "bossbar set rpg:lucifer_boss visible false",
        "bossbar set rpg:lucifer_boss players",
    ] + ["stopsound @a record %s" % m for m in sorted({v[5] for v in STAGES_BAR.values()})] + [
        "scoreboard players set #fight %s 0" % O,
        "scoreboard players set #stage %s 0" % O,
        "scoreboard players set #empty %s 0" % O,
        "scoreboard players set #wipe_t %s 0" % O,
        "scoreboard players set #had_player %s 0" % O,
        "scoreboard players set #tick %s 0" % O,
        "scoreboard players set #borrow_pct %s 0" % O,
        "scoreboard players set #keep_pos %s 0" % O,
        "scoreboard players set #p1_ult_n %s 0" % O,
        "scoreboard players set #p2_ult_n %s 0" % O,
        "scoreboard players set #m1_done %s 0" % O,
        "scoreboard players set #m2_done %s 0" % O,
        "scoreboard players set #m3_done %s 0" % O,
        "scoreboard players set #m4_done %s 0" % O,
        "scoreboard players set #m4_active %s 0" % O,
        "scoreboard players set #vo_l02 %s 0" % O,
        "scoreboard players set #vo_l04 %s 0" % O,
        "scoreboard players set #vo_l06 %s 0" % O,
        "scoreboard players set #vo_l07 %s 0" % O,
        "scoreboard players set #vo_l08 %s 0" % O,
        "scoreboard players set #vo_l14 %s 0" % O,
        "scoreboard players set #vo_l15 %s 0" % O,
        "scoreboard players set #vo_l16 %s 0" % O,
        "scoreboard players set #pool_r %s 0" % O,
        "scoreboard players set #pull_n %s 0" % O,
        "scoreboard players set #enraged %s 0" % O,
        "scoreboard players set #sins_one_done %s 0" % O,
    ])
    w("clear_player", [
        "tag @s remove rpg.lub.sanct",
        "tag @s remove rpg.lub.part",
        "tag @s remove rpg.lub.part_init",
        "tag @s remove rpg.lub.pend",
        "tag @s remove rpg.lub.entangled",
        "attribute @s minecraft:movement_speed modifier remove rpg:luf_entangle",
        "scoreboard players set @s rpg_lub_ap 0",
        "scoreboard players set @s rpg_lub_vm 0",
        "scoreboard players set @s rpg_lub_ent 0",
    ])
    w("clear_unit", [
        "execute on passengers run kill @s",
        "tp @s ~ -256 ~",
        "kill @s",
    ])

    # ---- 前两段音乐（三、四段由前端播）
    music = ["scoreboard players remove #bgm %s 1" % O]
    for s, v in STAGES_BAR.items():
        music.append("execute if score #bgm %s matches ..0 if score #stage %s matches %d run function %s/music/%d" % (O, O, s, B, s))
        # 前端（lufinal_cut.py）在开场过场一开始（约 17 秒前）已经放了一阶段曲：接着放，不从头重来（#bgm_keep rpg_lufinal = 1）
        keep = ["execute if score #bgm_keep rpg_lufinal matches 1.. run scoreboard players set #bgm %s %d" % (O, v[6] - 350),
                "execute if score #bgm_keep rpg_lufinal matches 1.. run return run scoreboard players set #bgm_keep rpg_lufinal 0"] if s == 1 else []
        w("music/%d" % s, keep + ["stopsound @a[distance=..%d] record %s" % (BAR_RANGE, m)
                           for m in sorted({x[5] for x in STAGES_BAR.values()})] + [
            "execute as @a[distance=..%d] at @s run playsound %s record @s ~ ~ ~ 1 1" % (BAR_RANGE, v[5]),
            "scoreboard players set #bgm %s %d" % (O, v[6]),
        ])
    w("music/tick", music)

    # ---- 调试指令（跳段、设血量、单独触发米迦勒、单独播过场、清场、发装备）
    build_debug()


def build_debug():
    w("debug/clear", [
        "scoreboard players set #cut rpg_lufinal 0",
        "function %s/clear" % B,
    ])
    w("debug/stage1", [
        "function %s/debug/clear" % B,
        "function %s/summon" % B,
    ])
    w("debug/stage2", [
        "# 召唤后直接打到一阶段底线，走正常的变身演出进入二阶段。",
        "function %s/debug/clear" % B,
        "function %s/summon" % B,
        "tag @e[%s,limit=1,sort=nearest] add rpg.lub.hp" % UNIT,
        "execute as @e[%s,limit=1,sort=nearest] run function %s/refill" % (UNIT, B),
        "scoreboard players set @e[%s,limit=1,sort=nearest] rpg_lub_v 10" % UNIT,
        "execute as @e[%s,limit=1,sort=nearest] run function %s/read_hp" % (UNIT, B),
        "scoreboard players set @e[%s,limit=1,sort=nearest] rpg_lub_h 1" % UNIT,
    ])
    w("debug/stage3", [
        "function %s/debug/clear" % B,
        "summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.center\"]}",
        "function %s/stage/begin3" % B,
    ])
    w("debug/stage4", [
        "function %s/debug/clear" % B,
        "summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.center\"]}",
        "function %s/stage/begin4" % B,
    ])
    w("debug/stage", [
        "# 宏参数：n（1..4）",
        "$function %s/debug/stage$(n)" % B,
    ])
    w("debug/hp", [
        "# 宏参数：v（1..1000），立即改写当前 BOSS 血量并刷新血条。",
        "# 虚拟血池（0.1 血）：真血保持满格",
        "$scoreboard players set @e[%s,limit=1] rpg_lub_v $(v)0" % UNIT,
        "execute as @e[%s,limit=1] run data merge entity @s {Health:%df}" % (UNIT, MAX),
        "$scoreboard players set @e[%s,limit=1] rpg_lub_h $(v)" % UNIT,
        "execute as @e[%s,limit=1] run function %s/bar" % (UNIT, B),
    ])
    for v in (500, 375, 333, 300, 250, 150, 1):
        w("debug/hp%d" % v, ["function %s/debug/hp {v:%d}" % (B, v)])

    w("debug/michael", [
        "# 宏参数：n（1..4），单独触发米迦勒虚影第 n 次出场",
        "$function %s/michael/appear {n:$(n)}" % LUF,
    ])
    w("debug/michael_hit", [
        "# 宏参数：n（1..4），模拟前端触发 #rpg:lufinal/michael_hit（空壳联调用）",
        "$data modify storage rpg:lufinal michael set value $(n)",
        "function #rpg:lufinal/michael_hit",
    ])
    for n in (1, 2, 3, 4):
        w("debug/michael%d" % n, ["function %s/michael/appear {n:%d}" % (LUF, n)])

    w("debug/cut", [
        "# 宏参数：id（\"A\"|\"B\"|\"C\"|\"D\"），单独播过场",
        "$function %s/cut/play {id:\"$(id)\"}" % LUF,
    ])
    w("debug/cut_end", [
        "# 宏参数：id（\"A\"|\"B\"|\"C\"|\"D\"），模拟前端过场结束并触发 #rpg:lufinal/cut_end（空壳联调用）",
        "scoreboard players set #cut rpg_lufinal 0",
        "$data modify storage rpg:lufinal last_cut set value \"$(id)\"",
        "function #rpg:lufinal/cut_end",
    ])
    for cid in ("A", "B", "C", "D"):
        w("debug/cut_%s" % cid.lower(), ["function %s/cut/play {id:\"%s\"}" % (LUF, cid)])

    w("debug/give_weapon", [
        "loot give @s loot rpg:lufinal/begin_end",
    ])
    w("debug/give_embers", [
        "function rpg:bossgen/give/ember_%d" % n for n in range(1, 8)
    ])
    w("debug/status", [
        "tellraw @s [\"\",{\"text\":\"[lufinal] \",\"color\":\"%s\"},{\"text\":\"stage=\"},{\"score\":{\"name\":\"#stage\",\"objective\":\"%s\"}},{\"text\":\" cut=\"},{\"score\":{\"name\":\"#cut\",\"objective\":\"rpg_lufinal\"}},{\"text\":\" pc=\"},{\"score\":{\"name\":\"#pc\",\"objective\":\"%s\"}},{\"text\":\" pool_r=\"},{\"score\":{\"name\":\"#pool_r\",\"objective\":\"%s\"}},{\"text\":\" pull_n=\"},{\"score\":{\"name\":\"#pull_n\",\"objective\":\"%s\"}}]"
        % (ui.MUTED, O, O, O, O),
    ])


MARK = "# 最终 Boss 路西法（add_lucifer_boss.py）"


def _path(rel):
    return os.path.join(FUNC, *rel.split("/")) + ".mcfunction"


def insert_after(rel, anchor, new):
    path = _path(rel)
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    if MARK in lines:
        return
    if anchor not in lines:
        raise AssertionError("%s: anchor line missing: %s" % (rel, anchor))
    i = lines.index(anchor) + 1
    lines[i:i] = [MARK, new]
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))


def prepend(rel, new):
    path = _path(rel)
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    if MARK in lines:
        return
    i = 0
    while i < len(lines) and lines[i].startswith("#"):
        i += 1
    lines[i:i] = [MARK, new]
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))


# =====================================================================================
# 最终 Boss 一、二阶段独有四招（保留原有演出与手感，补齐罪仆上限 4 与大招联动）
# =====================================================================================
FS = B + "/fs"
BROOD_CAP, BROOD_AT, BROOD_END = CAP_SERVANT, 18, 40
STAR_MARK, STAR_FALL, STAR_HIT, STAR_END, STAR_R, STAR_DMG, STAR_N = 4, 14, 34, 52, 3, 14, 4
THORN_AT, THORN_STEPS, THORN_STEP, THORN_END, THORN_DMG, THORN_N, THORN_RANGE = 10, 16, 1.2, 60, 8, 4, 20
SWORD_WARN, SWORD_TURN, SWORD_END, SWORD_IN, SWORD_OUT, SWORD_DMG, SWORD_SPIN = 30, 60, 94, 3, 14, 10, 6
FIRE = 0xFF7A2A


def final_skills():
    import add_lucifer_fight as lf

    def life(lines, kind, ticks):
        return [lines[0]] + lf.born(kind, ticks)

    def say_skill(text, name):
        return say(text, name=name)

    w("fs/pick", [
        "scoreboard players set @s rpg_lub_k 0",
        "scoreboard players add @s rpg_lub_j 1",
        "execute if score @s rpg_lub_j matches 2.. run scoreboard players set @s rpg_lub_j 0",
        "execute store result score #n %s if entity @e[tag=rpg.lub.unit]" % O,
        "execute if entity @s[tag=rpg.lu.phase2] if score @s rpg_lub_j matches 0 run return run function %s/thorn/start" % FS,
        "execute if entity @s[tag=rpg.lu.phase2] run return run function %s/sword/start" % FS,
        "execute if score @s rpg_lub_j matches 0 if score #n %s matches ..%d run return run function %s/brood/start" % (O, BROOD_CAP - 1, FS),
        "function %s/star/start" % FS,
    ])

    def begin1(pick):
        return ["scoreboard players set #pick rpg_l2_v %d" % pick, "function rpg:lucifer_fight/p1/begin",
                "scoreboard players set @s rpg_dm_cd 30"]

    def begin2(sk):
        return ["scoreboard players set @s rpg_l2_st 3", "scoreboard players set @s rpg_l2_t 0",
                "scoreboard players set @s rpg_l2_sk %d" % sk, "function rpg:lucifer_fight/hold",
                "scoreboard players set @s rpg_dm_cd 30"]

    # ---- 一阶段：蛇之后裔
    w("fs/brood/start", begin1(7) + ["function rpg:lucifer_lord/play/strong",
                                     say_skill("起来，我的后裔。", "蛇之后裔 · ")]
      + lf.prop("sigil", "root_sigil", lf.flat(0.01)) + [
        "particle %s ~ ~0.3 ~ 2 0.2 2 0.1 40" % lf.ROOT,
        "playsound minecraft:block.rooted_dirt.break hostile @a[distance=..32] ~ ~ ~ 1.2 0.6",
    ])
    w("fs/brood/tick", [
        "execute if score @s rpg_l2_t matches %d at @s positioned ^2.5 ^ ^1 run function %s/brood/one" % (BROOD_AT, FS),
        "execute if score @s rpg_l2_t matches %d at @s positioned ^-2.5 ^ ^1 run function %s/brood/one" % (BROOD_AT, FS),
        "execute if score @s rpg_l2_t matches %d.. run function rpg:lucifer_fight/free" % BROOD_END,
    ])
    one = ["# 一名罪仆从根须里爬出来（at 落点）：路西法柱下五名随机一名，遵循上限 4",
           "execute store result score #n %s if entity @e[tag=rpg.lub.unit]" % O,
           "execute if score #n %s matches %d.. run return 0" % (O, BROOD_CAP),
           "execute store result score #s %s run random value 1..5" % O]
    for i, sp in enumerate(lf.SPIRITS, 1):
        one.append("execute if score #s %s matches %d run function rpg:minion/summon/lucifer/%s" % (O, i, sp))
    one += ["tag @e[tag=rpg.demon.minion,tag=!rpg.lub.unit,distance=..2,limit=1,sort=nearest] add rpg.lub.unit"]
    one += lf.prop("vmark", "vine_mark", lf.flat(0.01)) + lf.sprite("burst", lf.xf(s=(lf.glyph_scale("burst", 2),) * 3)) + [
        "particle %s ~ ~0.4 ~ 0.6 0.3 0.6 0.1 30" % lf.ROOT,
        "particle %s ~ ~0.6 ~ 0.4 0.4 0.4 0.1 20" % lf.MOSS,
        "playsound minecraft:entity.skeleton.ambient hostile @a[distance=..24] ~ ~ ~ 1 0.6",
    ]
    w("fs/brood/one", one)

    # ---- 一阶段：晨星坠落
    w("fs/star/start", begin1(8) + ["function rpg:lucifer_lord/play/cast",
                                    say_skill("看哪，明亮之星，早晨之子，从天坠落。", "晨星坠落 · "),
                                    "playsound minecraft:block.beacon.activate hostile @a[distance=..40] ~ ~ ~ 1.2 1.6"])
    w("fs/star/tick", [
        "execute if score @s rpg_l2_t matches %d as @a[distance=..24,%s,sort=nearest,limit=%d] at @s run function %s/star/mark"
        % (STAR_MARK, SURV, STAR_N, FS),
        "execute if score @s rpg_l2_t matches %d as @e[type=minecraft:marker,tag=rpg.lub.star] at @s run function %s/star/fall"
        % (STAR_FALL, FS),
        "execute if score @s rpg_l2_t matches %d as @e[type=minecraft:marker,tag=rpg.lub.star] at @s run function %s/star/hit"
        % (STAR_HIT, FS),
        "execute if score @s rpg_l2_t matches %d.. run function rpg:lucifer_fight/free" % STAR_END,
    ])
    life_left = STAR_HIT - STAR_MARK + 2
    w("fs/star/mark", [
        'summon minecraft:marker ~ ~ ~ {Tags:["rpg.lu2f.fx","rpg.lu2f.pnew","rpg.lub.star"]}',
    ] + lf.born("line", life_left)
      + life(lf.prop("line", "fall_mark", lf.flat(STAR_R * 2)), "line", life_left)
      + life(lf.prop("line", "crown_ring", lf.flat(STAR_R * 2 + 0.6, 0.08)), "line", life_left) + [
        "particle %s ~ ~0.2 ~ %d 0.05 %d 0 20" % (lf.DUST, STAR_R - 1, STAR_R - 1),
        "playsound minecraft:block.amethyst_block.chime hostile @a[distance=..24] ~ ~ ~ 1.2 1.4",
    ])
    star = lf.sprite("glint", lf.xf(s=(lf.glyph_scale("glint", 2.6),) * 3))
    star = [star[0]] + lf.born("feather", 22)
    w("fs/star/fall", ["execute positioned ~ ~7 ~ run %s" % star[0]] + star[1:] + [
        "particle minecraft:end_rod ~ ~7 ~ 0.2 0.2 0.2 0.05 12 force",
        "playsound minecraft:entity.firework_rocket.launch hostile @a[distance=..32] ~ ~ ~ 1 0.6",
    ])
    w("fs/star/hit", ["tag @e[%s,limit=1,sort=nearest] add rpg.dm.cast" % UNIT,
                      "execute as @a[distance=..%s,%s] run function %s/star/dmg" % (STAR_R, SURV, FS),
                      "tag @e[%s] remove rpg.dm.cast" % UNIT]
      + lf.sprite("burst", lf.xf(s=(lf.glyph_scale("burst", 4),) * 3))
      + lf.prop("shock6", "shock_ring", lf.flat(0.5, 0.06)) + lf.prop("crack", "crack", lf.flat(3.5, 0.04)) + [
        "particle minecraft:flash{color:%d} ~ ~1 ~ 0 0 0 0 1 force" % int(ui.pillar(1)["lit"].lstrip("#"), 16),
        "particle %s ~ ~0.5 ~ 1.5 0.5 1.5 0.1 40" % lf.DUST_BIG,
        "particle minecraft:end_rod ~ ~0.5 ~ 0.5 0.5 0.5 0.15 20",
        "playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 0.9 1.2",
        "playsound minecraft:block.amethyst_block.break hostile @a[distance=..40] ~ ~ ~ 1.2 0.6",
        "kill @s",
    ])
    w("fs/star/dmg", lf.hit_lines(STAR_DMG, [("slowness", 2, 1)]))

    # ---- 二阶段：荆棘与蒺藜
    w("fs/thorn/start", begin2(7) + ["function rpg:lucifer_p2/play/jungleabomination_vineattack",
                                     say_skill("地必给你长出荆棘和蒺藜来。", "荆棘与蒺藜 · "),
                                     "playsound minecraft:block.rooted_dirt.break hostile @a[distance=..40] ~ ~ ~ 1.4 0.5",
                                     "tag @a remove rpg.lub.thit"])
    w("fs/thorn/tick", every_n(2, "@s rpg_l2_t") + [
        "execute if score @s rpg_l2_t matches %d as @a[distance=..%d,%s,sort=nearest,limit=%d] run function %s/thorn/aim"
        % (THORN_AT - 2, THORN_RANGE, SURV, THORN_N, FS),
        "execute if score @s rpg_l2_t matches %d..%d if score #m %s matches 0 as @e[type=minecraft:marker,tag=rpg.lub.thorn] at @s run function %s/thorn/step"
        % (THORN_AT, THORN_AT + THORN_STEPS * 2, O, FS),
        "execute if score @s rpg_l2_t matches %d run kill @e[type=minecraft:marker,tag=rpg.lub.thorn]" % (THORN_AT + THORN_STEPS * 2 + 1),
        "execute if score @s rpg_l2_t matches %d.. run function rpg:lucifer_fight/free" % THORN_END,
    ])
    w("fs/thorn/aim", [
        "execute at @e[%s,limit=1,sort=nearest] facing entity @s feet rotated ~ 0 run function %s/thorn/root" % (UNIT, FS),
    ])
    w("fs/thorn/root", ['summon minecraft:marker ~ ~ ~ {Tags:["rpg.lu2f.fx","rpg.lu2f.pnew","rpg.lub.thorn"]}',
                        "execute as @e[type=minecraft:marker,tag=rpg.lu2f.pnew,tag=rpg.lub.thorn] run tp @s ^ ^ ^2 ~ ~"]
      + lf.born("line", THORN_STEPS * 2 + 8))
    spike = lf.prop("spike", "rpg:lucifer_props/spike", lf.xf(t=(0, -3.9, 0), s=(lf.props.SCALE * 0.55,) * 3))
    w("fs/thorn/step", [
        "execute positioned ^ ^ ^%s positioned over motion_blocking_no_leaves run tp @s ~ ~ ~ ~ 0" % THORN_STEP,
        "execute at @s run %s" % spike[0],
    ] + spike[1:] + [
        "execute at @s run particle %s ~ ~0.2 ~ 0.4 0.1 0.4 0.1 8" % lf.ROOT,
        "tag @e[%s,limit=1,sort=nearest] add rpg.dm.cast" % UNIT,
        "execute at @s as @a[distance=..1.4,%s,tag=!rpg.lub.thit] run function %s/thorn/dmg" % (SURV, FS),
        "tag @e[%s] remove rpg.dm.cast" % UNIT,
        "execute at @s run playsound minecraft:block.big_dripleaf.break hostile @a[distance=..20] ~ ~ ~ 0.5 0.6",
    ])
    w("fs/thorn/dmg", ["tag @s add rpg.lub.thit"] + lf.hit_lines(THORN_DMG, [("slowness", 3, 1)]))

    # ---- 二阶段：火焰的剑
    blade = ('summon minecraft:item_display ~ ~1.2 ~ {Tags:["rpg.lu2f.fx","rpg.lu2f.pnew","rpg.lub.sword"],'
             'item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/beam",'
             '"minecraft:custom_model_data":{colors:[%d]}}},brightness:{sky:15,block:15},teleport_duration:1,view_range:3f,'
             'interpolation_duration:6,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],'
             'translation:[0f,0f,%gf],scale:[0.05f,0.4f,%gf]}}' % (FIRE, (SWORD_IN + SWORD_OUT) / 2.0, SWORD_OUT - SWORD_IN))
    w("fs/sword/start", begin2(8) + ["function rpg:lucifer_p2/play/jungleabomination_summon",
                                     say_skill("基路伯和四面转动发火焰的剑，要把守生命树的道路。", "火焰的剑 · "),
                                     "playsound minecraft:item.firecharge.use hostile @a[distance=..40] ~ ~ ~ 1.4 0.5",
                                     "tag @a remove rpg.lub.shit",
                                     blade,
                                     "execute as @e[tag=rpg.lu2f.pnew,tag=rpg.lub.sword] at @s rotated as @e[%s,limit=1,sort=nearest] run tp @s ~ ~ ~ ~ 0" % UNIT]
      + lf.born("line", SWORD_END - 2) + lf.prop("cring12", "crown_ring", lf.flat(0.01)))
    ring = []
    for k in range(16):
        a = 2 * math.pi * k / 16
        ring.append("particle minecraft:flame ~%.2f ~0.3 ~%.2f 0.1 0.1 0.1 0 2" % (SWORD_OUT * math.cos(a), SWORD_OUT * math.sin(a)))
        if k % 2 == 0:
            ring.append("particle minecraft:flame ~%.2f ~0.3 ~%.2f 0.05 0.1 0.05 0 2" % (SWORD_IN * math.cos(a), SWORD_IN * math.sin(a)))
    w("fs/sword/warn", ring)
    reach = []
    d = SWORD_IN + 0.5
    while d <= SWORD_OUT:
        reach.append("execute positioned ^ ^ ^%s positioned ~ ~-1.2 ~ as @a[distance=..1.5,%s,tag=!rpg.lub.shit] run function %s/sword/dmg" % (d, SURV, FS))
        d += 1.5
    w("fs/sword/tick", every_n(4, "@s rpg_l2_t") + [
        "execute if score @s rpg_l2_t matches 2..%d if score #m %s matches 0 at @s run function %s/sword/warn" % (SWORD_WARN, O, FS),
        "execute if score @s rpg_l2_t matches %d as @e[tag=rpg.lub.sword] run data merge entity @s "
        "{start_interpolation:0,interpolation_duration:6,transformation:{scale:[0.9f,0.9f,%gf]}}" % (SWORD_WARN - 6, SWORD_OUT - SWORD_IN),
        "execute if score @s rpg_l2_t matches %d..%d as @e[tag=rpg.lub.sword] at @s run function %s/sword/turn"
        % (SWORD_WARN, SWORD_WARN + SWORD_TURN, FS),
        "execute if score @s rpg_l2_t matches %d run kill @e[tag=rpg.lub.sword]" % (SWORD_WARN + SWORD_TURN + 1),
        "execute if score @s rpg_l2_t matches %d.. run function rpg:lucifer_fight/free" % SWORD_END,
    ])
    w("fs/sword/turn", [
        "tp @s ~ ~ ~ ~%d 0" % SWORD_SPIN,
        "tag @e[%s,limit=1,sort=nearest] add rpg.dm.cast" % UNIT,
        "execute rotated as @s run function %s/sword/reach" % FS,
        "tag @e[%s] remove rpg.dm.cast" % UNIT,
        "execute rotated as @s positioned ^ ^ ^%g run particle minecraft:flame ~ ~ ~ 1 0.3 1 0.02 6" % ((SWORD_IN + SWORD_OUT) / 2.0),
        "execute rotated as @s positioned ^ ^ ^%d run particle minecraft:lava ~ ~ ~ 0.3 0.2 0.3 0 1" % (SWORD_OUT - 1),
    ])
    w("fs/sword/reach", reach)
    w("fs/sword/dmg", ["tag @s add rpg.lub.shit", "execute at @s run particle minecraft:flame ~ ~1 ~ 0.3 0.5 0.3 0.05 12"]
      + lf.hit_lines(SWORD_DMG, []) + ["data merge entity @s {Fire:80s}"])

    # ---- 挂进领主战招式分派（一阶段 p1/skill、二阶段 skill/tick）
    tick1 = "scoreboard players add @s rpg_l2_t 1"
    insert_after("lucifer_fight/p1/skill", tick1, "\n".join([
        "execute if score @s rpg_l2_sk matches 17 run return run function %s/brood/tick" % FS,
        "execute if score @s rpg_l2_sk matches 18 run return run function %s/star/tick" % FS,
        "execute if score @s rpg_l2_sk matches 20 run return run function %s/p1/borrow/tick" % B,
        "execute if score @s rpg_l2_sk matches 21 run return run function %s/p1/throne/tick" % B,
    ]))
    insert_after("lucifer_fight/skill/tick", tick1, "\n".join([
        "execute if score @s rpg_l2_sk matches 7 run return run function %s/thorn/tick" % FS,
        "execute if score @s rpg_l2_sk matches 8 run return run function %s/sword/tick" % FS,
        "execute if score @s rpg_l2_sk matches 22 run return run function %s/p2/qvine/tick" % B,
        "execute if score @s rpg_l2_sk matches 23 run return run function %s/p2/whisperer/tick" % B,
        "execute if score @s rpg_l2_sk matches 24 run return run function %s/p2/leaper/tick" % B,
        "execute if score @s rpg_l2_sk matches 25 run return run function %s/p2/seed/tick" % B,
    ]))


def hook():
    # 一阶段外观只给带 rpg.advent 的领主换装，这里给最终 Boss 加一条换装入口（排除二/三/四阶段）。
    lu_tick = _path("lucifer_lord/tick")
    old_line = "execute as @e[type=minecraft:vindicator,tag=rpg.lub,tag=!rpg.lu,tag=!rpg.lu.phase2] at @s run function rpg:lucifer_lord/dress"
    new_line = "execute as @e[type=minecraft:vindicator,tag=rpg.lub,tag=!rpg.lu,tag=!rpg.lu.phase2,tag=!rpg.lu.phase3,tag=!rpg.lu.phase4] at @s run function rpg:lucifer_lord/dress"
    with open(lu_tick, encoding="utf-8") as fh:
        src = fh.read()
    if old_line in src:
        with open(lu_tick, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(src.replace(old_line, new_line, 1))
    else:
        insert_after(
            "lucifer_lord/tick",
            "execute as @e[type=minecraft:vindicator,tag=rpg.advent,tag=!rpg.lu,tag=!rpg.lu.phase2,scores={rpg_dm_lord=1}] at @s run function rpg:lucifer_lord/dress",
            new_line,
        )
    # 新约技能按最大生命百分比结算；Boss 血池大，改走末影之心那套固定伤害。
    for rel, target in (("divine/damage/new_target", "new_target"), ("divine/damage/old_target", "old_target"),
                        ("divine/damage/field_target", "field_target"), ("divine/judgment/strike", "judgment_target")):
        prepend(rel, "execute if entity @s[tag=rpg.lub] run return run function %s/divine/%s" % (B, target))
    # 2026-12-06（用户：BOSS 还是会被直接打死）：末影之心那套走 rpg:divine_light，它在 #bypasses_invulnerability 里，
    # 保命物（death_protection）挡不住——残血时一记新约就真死了，一阶段死了整场直接结束。
    # 路西法改吃同样数值的普通魔法伤害，归到施法者名下，保命物照常接住，换段由血量底线处理。
    for target, amount in (("new_target", 120), ("old_target", 100), ("field_target", 80), ("judgment_target", 120)):
        w("divine/%s" % target, [
            "# 新约技能打到路西法：固定 %d 点魔法伤害（不绕过保命物）" % amount,
            "execute if entity @a[tag=rpg.divine.cast,limit=1] run damage @s %d minecraft:magic by @a[tag=rpg.divine.cast,limit=1,sort=nearest]" % amount,
            "execute unless entity @a[tag=rpg.divine.cast,limit=1] run damage @s %d minecraft:magic" % amount,
            "particle minecraft:enchanted_hit ~ ~3 ~ 0.8 1.5 0.8 0.1 16 normal",
        ])
    hook_tag(DP, "load", "%s/load" % B, False)
    hook_tag(DP, "tick", "%s/tick" % B, True)


def main():
    wr = Writer(DP)
    build_core(wr)
    final_skills()
    clue_n, dmg_n = lfb.build(wr)
    lfp12.build(wr)
    lfp3.build(wr)
    lfp4.build(wr)
    lfwpn.build(wr)
    hook()
    count = sum(len(fs) for _, _, fs in os.walk(OUT))
    print("lucifer_boss (4-stage final): %d functions; borrow patched %d clues + %d dmg files" % (count, clue_n, dmg_n))


if __name__ == "__main__":
    main()
