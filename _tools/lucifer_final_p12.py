# -*- coding: utf-8 -*-
"""路西法终战 · 一阶段与二阶段新增玩法逻辑。

一阶段（晨星之蛇）：
  - 七罪借权（每第 4 次出招，六柱不重复轮转，提前 0.8s 点柱+U07，L02 首次配音，0.8x 伤害）
  - 傲慢者的僭越（血量 <= 500 触发一次，登王座 6s 受到伤害 x1.5，连亮两柱连放两招，L03）
  - 万蛇加冕首次配音 L04；第二次（血量 375）召唤米迦勒虚影 1（本次大招伤害 -50%）

二阶段（知善恶树）：
  - 毒刺藤阵（4 株可击毁毒刺藤，存活 12s，每 2s 射毒刺 5 伤 + 中毒 3s）
  - 低语者（召 2 只，上限 3 只，瞬移至玩家身后藤缠 1.5s + 4 伤）
  - 跃叶（召 1 只，上限 1 只，高跳砸地 r=4 10 伤 + 击飞）
  - 腐化种子（点名最多 3 人，2s 后炸成 r=3 持续 5s 毒雾，每秒 3 伤 + 中毒）
  - 七罪果（6 颗青果，每 25s 熟 1 颗，8s 后落地全额释放领主招；3 下近战/弓箭可打掉并硬直树 2s；
           失乐园时全部剩余果坠落且伤害减半；首熟 L07）
  - 失乐园首次配音 L08；第二次（血量 333）结束时召唤米迦勒虚影 2（斩藤 + 露花心 6s 受到伤害 x1.5）
"""

from lucifer_final_lib import (
    B, BAR_RANGE, BORROW_LORDS, CAP_LEAPER, CAP_WHISPERER, FIGHT, LUF, O,
    REAL_P, SURV, UNIT, boss_dmg_player, every_n, spawn_rig_lines,
    store_pos_xyz, store_pos_xz,
)


def _begin1(sk_id, cd=50):
    return [
        "scoreboard players set @s rpg_l2_st 3",
        "scoreboard players set @s rpg_l2_t 0",
        "scoreboard players set @s rpg_l2_sk %d" % sk_id,
        "function %s/hold" % FIGHT,
        "scoreboard players set @s rpg_dm_cd %d" % cd,
    ]


def _begin2(sk_id, cd=45):
    return [
        "scoreboard players set @s rpg_l2_st 3",
        "scoreboard players set @s rpg_l2_t 0",
        "scoreboard players set @s rpg_l2_sk %d" % sk_id,
        "function %s/hold" % FIGHT,
        "scoreboard players set @s rpg_dm_cd %d" % cd,
    ]


def build_stage1(wr):
    # ---- 战斗台词 L02 / L04 / L06 / L07 / L08 一次触发封装
    for lid in ("L02", "L04", "L06", "L07", "L08"):
        low = lid.lower()
        wr.w("vo/%s" % low, [
            "execute if score #vo_%s %s matches 1 run return 0" % (low, O),
            "scoreboard players set #vo_%s %s 1" % (low, O),
            "function %s/vo/say {id:\"%s\"}" % (LUF, lid),
        ])

    # ---- 一阶段：七罪借权（sk=20）
    wr.w("p1/borrow/start", _begin1(20, 50) + [
        "scoreboard players set @s rpg_lub_b 0",
        "function %s/borrow/draw" % B,
        "scoreboard players operation #b1_lord %s = #pick_lord %s" % (O, O),
        "function %s/borrow/warn_p1" % B,
        "function %s/vo/l02" % B,
    ])
    wr.w("p1/borrow/tick", [
        "execute if score @s rpg_l2_t matches 16 run function %s/p1/borrow/fire" % B,
        "execute if score @s rpg_l2_t matches 32.. run function %s/free" % FIGHT,
    ])
    wr.w("p1/borrow/fire", [
        "function rpg:lucifer_lord/play/cast",
        "scoreboard players operation #pick_lord %s = #b1_lord %s" % (O, O),
        "function %s/borrow/dispatch_p1" % B,
    ])

    # ---- 一阶段：傲慢者的僭越（血量 <= 500 触发一次，sk=21，6 秒易伤 x1.5）
    wr.w("p1/throne/start", [
        "function %s/cancel" % FIGHT,
        "tag @s add rpg.lub.throne_done",
        "tag @s add rpg.lub.throne",
    ] + _begin1(21, 60) + [
        "function %s/fx/throne/rise" % LUF,
        "function %s/vo/say {id:\"L03\"}" % LUF,
        "# 同时点亮两根不重复的罪柱，连放两招普通技能",
        "function %s/borrow/draw" % B,
        "scoreboard players operation #th_l1 %s = #pick_lord %s" % (O, O),
        "function %s/borrow/warn_p1" % B,
        "function %s/borrow/draw" % B,
        "scoreboard players operation #th_l2 %s = #pick_lord %s" % (O, O),
        "function %s/borrow/warn_p1" % B,
    ])
    wr.w("p1/throne/tick", [
        "execute if score @s rpg_l2_t matches 16 run function %s/p1/throne/fire1" % B,
        "execute if score @s rpg_l2_t matches 56 run function %s/p1/throne/fire2" % B,
        "execute if score @s rpg_l2_t matches 120.. run function %s/p1/throne/end" % B,
    ])
    wr.w("p1/throne/fire1", [
        "function rpg:lucifer_lord/play/cast",
        "scoreboard players operation #pick_lord %s = #th_l1 %s" % (O, O),
        "function %s/borrow/dispatch_p1" % B,
    ])
    wr.w("p1/throne/fire2", [
        "function rpg:lucifer_lord/play/cast",
        "scoreboard players operation #pick_lord %s = #th_l2 %s" % (O, O),
        "function %s/borrow/dispatch_p1" % B,
    ])
    wr.w("p1/throne/end", [
        "tag @s remove rpg.lub.throne",
        "function %s/fx/throne/break" % LUF,
        "function %s/free" % FIGHT,
    ])


def build_stage2_skills(wr):
    # ---- 二阶段新招总选招器（4 招轮流，触召唤上限自动改放别招）
    wr.w("p2/new/pick", [
        "scoreboard players add @s rpg_lub_b 1",
        "execute if score @s rpg_lub_b matches 4.. run scoreboard players set @s rpg_lub_b 0",
        "execute if score @s rpg_lub_b matches 0 run return run function %s/p2/qvine/start" % B,
        "execute if score @s rpg_lub_b matches 1 run return run function %s/p2/whisperer/start" % B,
        "execute if score @s rpg_lub_b matches 2 run return run function %s/p2/leaper/start" % B,
        "function %s/p2/seed/start" % B,
    ])

    # ---- 1) 毒刺藤阵（sk=22）：4 株毒刺藤，存活 12s，每 2s 射一根毒刺（5 伤 + 中毒 3s），可打掉
    wr.w("p2/qvine/start", _begin2(22, 50) + [
        "function rpg:lucifer_p2/play/jungleabomination_vineattack",
    ])
    wr.w("p2/qvine/tick", [
        "execute if score @s rpg_l2_t matches 14 at @s run function %s/p2/qvine/spawn4" % B,
        "execute if score @s rpg_l2_t matches 34.. run function %s/free" % FIGHT,
    ])
    wr.w("p2/qvine/spawn4", [
        "execute positioned ~8 ~ ~4 run function %s/p2/qvine/spawn_one" % B,
        "execute positioned ~-8 ~ ~4 run function %s/p2/qvine/spawn_one" % B,
        "execute positioned ~4 ~ ~-8 run function %s/p2/qvine/spawn_one" % B,
        "execute positioned ~-4 ~ ~-8 run function %s/p2/qvine/spawn_one" % B,
    ])
    wr.w("p2/qvine/spawn_one", [
        "# 在落点生成一根原作藤蔓模型（rpg:lucifer_vine/spawn）+ 一只隐形可受击碰撞体（20 血）",
        "scoreboard players add #vid %s 1" % O,
        "function rpg:lucifer_vine/spawn",
        "execute as @e[type=minecraft:armor_stand,tag=rpg.luv.new,distance=..2,limit=1,sort=nearest] run scoreboard players set @s rpg_luv_l 240",
        "execute as @e[type=minecraft:armor_stand,tag=rpg.luv.new,distance=..2,limit=1,sort=nearest] run scoreboard players operation @s rpg_lub_id = #vid %s" % O,
        "tag @e[type=minecraft:armor_stand,tag=rpg.luv.new,distance=..2,limit=1,sort=nearest] add rpg.lub.qv_root",
        "tag @e[type=minecraft:armor_stand,tag=rpg.luv.new,distance=..2,limit=1,sort=nearest] remove rpg.luv.new",
        "summon minecraft:slime ~ ~ ~ {Size:2,NoAI:1b,NoGravity:1b,Silent:1b,PersistenceRequired:1b,Health:20f,"
        "Tags:[\"rpg.lub.qvine\",\"rpg.lub.mob\",\"rpg.lub.qv_new\"],"
        "attributes:[{id:\"minecraft:max_health\",base:20f}],"
        "active_effects:[{id:\"minecraft:invisibility\",duration:-1,amplifier:0,show_particles:0b}]}",
        "scoreboard players operation @e[tag=rpg.lub.qv_new] rpg_lub_id = #vid %s" % O,
        "scoreboard players set @e[tag=rpg.lub.qv_new] rpg_lub_t 240",
        "scoreboard players set @e[tag=rpg.lub.qv_new] rpg_lub_cd 40",
        "tag @e[tag=rpg.lub.qv_new] remove rpg.lub.qv_new",
    ])
    wr.w("p2/qvine/tick_one", [
        "scoreboard players remove @s rpg_lub_t 1",
        "execute if score @s rpg_lub_t matches ..0 run return run function %s/p2/qvine/die" % B,
        "scoreboard players remove @s rpg_lub_cd 1",
        "execute if score @s rpg_lub_cd matches 1.. run return 0",
        "scoreboard players set @s rpg_lub_cd 40",
        "execute if entity @a[distance=..24,%s] run function %s/p2/qvine/shoot" % (SURV, B),
    ])
    wr.w("p2/qvine/die", [
        "scoreboard players operation #qid %s = @s rpg_lub_id" % O,
        "execute as @e[type=minecraft:armor_stand,tag=rpg.lub.qv_root] if score @s rpg_lub_id = #qid %s run function rpg:lucifer_vine/retract" % O,
        "tp @s ~ -256 ~",
        "kill @s",
    ])
    wr.w("p2/qvine/shoot", [
        "execute as @a[distance=..24,%s,limit=1,sort=nearest] run function %s/p2/qvine/store_tgt" % (SURV, B),
        "function %s/fx/quill/fire with storage rpg:lub_m m" % LUF,
        "execute positioned ~ ~1.4 ~ facing entity @a[distance=..24,%s,limit=1,sort=nearest] eyes run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.quill\",\"rpg.lub.q_new\"]}" % SURV,
        "execute as @e[type=minecraft:marker,tag=rpg.lub.q_new] at @s facing entity @a[distance=..24,%s,limit=1,sort=nearest] eyes run tp @s ~ ~ ~ ~ ~" % SURV,
        "scoreboard players set @e[type=minecraft:marker,tag=rpg.lub.q_new] rpg_lub_t 24",
        "tag @e[type=minecraft:marker,tag=rpg.lub.q_new] remove rpg.lub.q_new",
    ])
    wr.w("p2/qvine/store_tgt", store_pos_xyz())
    wr.w("p2/qvine/root_check", [
        "# 若对应碰撞体已被玩家打死，立即播缩回动作",
        "execute if entity @s[tag=rpg.luv.dying] run return 0",
        "scoreboard players operation #qid %s = @s rpg_lub_id" % O,
        "scoreboard players set #found %s 0" % O,
        "execute as @e[tag=rpg.lub.qvine] if score @s rpg_lub_id = #qid %s run scoreboard players set #found %s 1" % (O, O),
        "execute if score #found %s matches 0 run function rpg:lucifer_vine/retract" % O,
    ])
    wr.w("p2/quill/step", [
        "scoreboard players remove @s rpg_lub_t 1",
        "execute if score @s rpg_lub_t matches ..0 run return run kill @s",
        "tp @s ^ ^ ^1.1",
        "execute unless block ~ ~ ~ #minecraft:replaceable run return run kill @s",
        "execute positioned ~ ~-0.6 ~ if entity @a[distance=..1.4,%s] run return run function %s/p2/quill/hit" % (SURV, B),
    ])
    wr.w("p2/quill/hit", store_pos_xyz() + [
        "function %s/fx/quill/hit with storage rpg:lub_m m" % LUF,
        "execute positioned ~ ~-0.6 ~ as @a[distance=..1.4,%s,limit=1,sort=nearest] run function %s/p2/quill/dmg" % (SURV, B),
        "kill @s",
    ])
    wr.w("p2/quill/dmg", [
        boss_dmg_player(5, "minecraft:magic"),
        "effect give @s minecraft:poison 3 0 true",
    ])

    # ---- 2) 低语者（sk=23）：召 2 只，场上最多 3 只；瞬移到玩家身后、藤缠 1.5s
    wr.w("p2/whisperer/start", [
        "execute store result score #nw %s if entity @e[tag=rpg.lub.whisp]" % O,
        "execute if score #nw %s matches %d.. run return run function %s/p2/seed/start" % (O, CAP_WHISPERER, B),
    ] + _begin2(23, 50) + [
        "function rpg:lucifer_p2/play/jungleabomination_summon",
    ])
    wr.w("p2/whisperer/tick", [
        "execute if score @s rpg_l2_t matches 14 at @s positioned ^3 ^ ^2 run function %s/p2/whisperer/one" % B,
        "execute if score @s rpg_l2_t matches 14 at @s positioned ^-3 ^ ^2 run function %s/p2/whisperer/one" % B,
        "execute if score @s rpg_l2_t matches 34.. run function %s/free" % FIGHT,
    ])
    wr.w("p2/whisperer/one", [
        "execute store result score #nw %s if entity @e[tag=rpg.lub.whisp]" % O,
        "execute if score #nw %s matches %d.. run return 0" % (O, CAP_WHISPERER),
        "scoreboard players add #mid %s 1" % O,
        "summon minecraft:husk ~ ~ ~ {Silent:1b,PersistenceRequired:1b,Health:36f,"
        "Tags:[\"rpg.lub.whisp\",\"rpg.lub.mob\",\"rpg.lub.w_new\"],"
        "attributes:[{id:\"minecraft:max_health\",base:36f},{id:\"minecraft:attack_damage\",base:5f},{id:\"minecraft:movement_speed\",base:0.25f}],"
        "active_effects:[{id:\"minecraft:invisibility\",duration:-1,amplifier:0,show_particles:0b}]}",
        "scoreboard players operation @e[tag=rpg.lub.w_new] rpg_lub_id = #mid %s" % O,
        "scoreboard players set @e[tag=rpg.lub.w_new] rpg_lub_cd 60",
        "execute as @e[tag=rpg.lub.w_new,limit=1] at @s run function %s/p2/whisperer/rig" % B,
        "tag @e[tag=rpg.lub.w_new] remove rpg.lub.w_new",
    ])
    wr.w("p2/whisperer/rig", spawn_rig_lines("rpg:whisperer/summon", "rpg.lub.w_rig", invuln=True, id_from_self=True))
    wr.w("p2/whisperer/tick_one", [
        "scoreboard players remove @s rpg_lub_cd 1",
        "execute if score @s rpg_lub_cd matches 1.. run return 0",
        "scoreboard players set @s rpg_lub_cd 80",
        "execute if entity @a[distance=..20,%s] run function %s/p2/whisperer/blink" % (SURV, B),
    ])
    wr.w("p2/whisperer/blink", [
        "scoreboard players operation #wid %s = @s rpg_lub_id" % O,
        "execute as @e[tag=rpg.lub.w_rig] if score @s rpg_lub_id = #wid %s at @s run function %s/fx/whisperer/blink" % (O, LUF),
        "execute as @e[tag=rpg.lub.w_rig] if score @s rpg_lub_id = #wid %s at @s run function rpg:whisperer/anim/teleport" % O,
        "# 瞬移到目标玩家身后 2 格并藤缠 1.5 秒（30 刻属性定身）",
        "tag @a[distance=..20,%s,limit=1,sort=nearest] add rpg.lub.wtgt" % SURV,
        "execute at @a[tag=rpg.lub.wtgt,limit=1] rotated as @a[tag=rpg.lub.wtgt,limit=1] positioned ^ ^ ^-2 run tp @s ~ ~ ~",
        "execute as @e[tag=rpg.lub.w_rig] if score @s rpg_lub_id = #wid %s at @s run function rpg:whisperer/anim/attack" % O,
        "execute as @a[tag=rpg.lub.wtgt] run function %s/p2/whisperer/entangle" % B,
        "tag @a[tag=rpg.lub.wtgt] remove rpg.lub.wtgt",
    ])
    wr.w("p2/whisperer/entangle", [
        "scoreboard players set @s rpg_lub_ent 30",
        "tag @s add rpg.lub.entangled",
        "attribute @s minecraft:movement_speed modifier remove rpg:luf_entangle",
        "attribute @s minecraft:movement_speed modifier add rpg:luf_entangle -1 add_multiplied_total",
        boss_dmg_player(4, "minecraft:magic"),
    ])
    # 精准按 ID 同步 rig 位置（支持多只低语者同时在场不串位）
    wr.w("p2/whisperer/rig_sync", [
        "scoreboard players operation #wid %s = @s rpg_lub_id" % O,
        "tag @s add rpg.lub.rs_cur",
        "scoreboard players set #found %s 0" % O,
        "execute as @e[tag=rpg.lub.whisp] if score @s rpg_lub_id = #wid %s at @s run function %s/p2/rig_tp_cur" % (O, B),
        "tag @s remove rpg.lub.rs_cur",
        "execute if score #found %s matches 0 run function %s/clear_unit" % (O, B),
    ])
    wr.w("p2/rig_tp_cur", [
        "scoreboard players set #found %s 1" % O,
        "tp @e[tag=rpg.lub.rs_cur,limit=1] ~ ~ ~ ~ 0",
    ])

    # ---- 3) 跃叶（sk=24）：召 1 只，场上最多 1 只；高跳砸地（r=4, 10 伤, 击飞）
    wr.w("p2/leaper/start", [
        "execute store result score #nl %s if entity @e[tag=rpg.lub.leap]" % O,
        "execute if score #nl %s matches %d.. run return run function %s/p2/qvine/start" % (O, CAP_LEAPER, B),
    ] + _begin2(24, 50) + [
        "function rpg:lucifer_p2/play/jungleabomination_summon",
    ])
    wr.w("p2/leaper/tick", [
        "execute if score @s rpg_l2_t matches 14 at @s positioned ^ ^ ^3 run function %s/p2/leaper/one" % B,
        "execute if score @s rpg_l2_t matches 34.. run function %s/free" % FIGHT,
    ])
    wr.w("p2/leaper/one", [
        "execute store result score #nl %s if entity @e[tag=rpg.lub.leap]" % O,
        "execute if score #nl %s matches %d.. run return 0" % (O, CAP_LEAPER),
        "scoreboard players add #mid %s 1" % O,
        "summon minecraft:husk ~ ~ ~ {Silent:1b,PersistenceRequired:1b,Health:80f,"
        "Tags:[\"rpg.lub.leap\",\"rpg.lub.mob\",\"rpg.lub.l_new\"],"
        "attributes:[{id:\"minecraft:max_health\",base:80f},{id:\"minecraft:attack_damage\",base:7f},"
        "{id:\"minecraft:scale\",base:1.4f},{id:\"minecraft:knockback_resistance\",base:0.6f}],"
        "active_effects:[{id:\"minecraft:invisibility\",duration:-1,amplifier:0,show_particles:0b}]}",
        "scoreboard players operation @e[tag=rpg.lub.l_new] rpg_lub_id = #mid %s" % O,
        "scoreboard players set @e[tag=rpg.lub.l_new] rpg_lub_cd 70",
        "scoreboard players set @e[tag=rpg.lub.l_new] rpg_lub_t 0",
        "execute as @e[tag=rpg.lub.l_new,limit=1] at @s run function %s/p2/leaper/rig" % B,
        "tag @e[tag=rpg.lub.l_new] remove rpg.lub.l_new",
    ])
    wr.w("p2/leaper/rig", spawn_rig_lines("rpg:leaper/summon", "rpg.lub.l_rig", invuln=True, id_from_self=True))
    wr.w("p2/leaper/tick_one", [
        "execute if score @s rpg_lub_t matches 1.. run return run function %s/p2/leaper/air" % B,
        "scoreboard players remove @s rpg_lub_cd 1",
        "execute if score @s rpg_lub_cd matches 1.. run return 0",
        "scoreboard players set @s rpg_lub_cd 90",
        "execute if entity @a[distance=..16,%s] run function %s/p2/leaper/jump" % (SURV, B),
    ])
    wr.w("p2/leaper/jump", [
        "scoreboard players set @s rpg_lub_t 20",
        "scoreboard players operation #lid %s = @s rpg_lub_id" % O,
        "execute as @e[tag=rpg.lub.l_rig] if score @s rpg_lub_id = #lid %s at @s run function rpg:leaper/anim/leap" % O,
        "execute as @a[distance=..16,%s,limit=1,sort=nearest] run function %s/p2/leaper/warn" % (SURV, B),
        "execute store result score #lx %s run data get entity @s Pos[0] 100" % O,
        "execute store result score #lz %s run data get entity @s Pos[2] 100" % O,
        "execute store result score #tx %s run data get entity @a[distance=..16,%s,limit=1,sort=nearest] Pos[0] 100" % (O, SURV),
        "execute store result score #tz %s run data get entity @a[distance=..16,%s,limit=1,sort=nearest] Pos[2] 100" % (O, SURV),
        "scoreboard players operation #tx %s -= #lx %s" % (O, O),
        "scoreboard players operation #tz %s -= #lz %s" % (O, O),
        "execute store result entity @s Motion[0] double 0.0011 run scoreboard players get #tx %s" % O,
        "execute store result entity @s Motion[2] double 0.0011 run scoreboard players get #tz %s" % O,
        "data modify entity @s Motion[1] set value 0.85d",
    ])
    wr.w("p2/leaper/warn", store_pos_xz() + [
        "data modify storage rpg:lub_m m.r set value 4",
        "data modify storage rpg:lub_m m.t set value 20",
        "function %s/fx/warn_circle with storage rpg:lub_m m" % LUF,
    ])
    wr.w("p2/leaper/air", [
        "scoreboard players remove @s rpg_lub_t 1",
        "execute if score @s rpg_lub_t matches 1.. run return 0",
        "# 落地砸地（r=4, 10 伤, 击飞）",
        "scoreboard players operation #lid %s = @s rpg_lub_id" % O,
        "execute as @e[tag=rpg.lub.l_rig] if score @s rpg_lub_id = #lid %s at @s run function rpg:leaper/anim/slam" % O,
    ] + store_pos_xz() + [
        "function %s/fx/leaper/slam with storage rpg:lub_m m" % LUF,
        "execute as @a[distance=..4,%s] at @s run function %s/p2/leaper/hit" % (SURV, B),
    ])
    wr.w("p2/leaper/hit", [
        boss_dmg_player(10, "minecraft:mob_attack"),
        "effect give @s minecraft:levitation 1 1 true",
        "execute facing entity @e[tag=rpg.lub.leap,limit=1,sort=nearest] feet if block ^ ^ ^-2.5 #minecraft:replaceable if block ^ ^1 ^-2.5 #minecraft:replaceable run tp @s ^ ^ ^-2.5",
    ])
    wr.w("p2/leaper/rig_sync", [
        "scoreboard players operation #lid %s = @s rpg_lub_id" % O,
        "tag @s add rpg.lub.rs_cur",
        "scoreboard players set #found %s 0" % O,
        "execute as @e[tag=rpg.lub.leap] if score @s rpg_lub_id = #lid %s at @s run function %s/p2/rig_tp_cur" % (O, B),
        "tag @s remove rpg.lub.rs_cur",
        "execute if score #found %s matches 0 run function %s/clear_unit" % (O, B),
    ])

    # ---- 4) 腐化种子（sk=25）：朝最多 3 名玩家撒种，2s 后炸成 r=3 持续 5s 毒雾（每秒 3 伤 + 中毒）
    wr.w("p2/seed/start", _begin2(25, 45) + [
        "function rpg:lucifer_p2/play/jungleabomination_projectileattack_start",
    ])
    wr.w("p2/seed/tick", [
        "execute if score @s rpg_l2_t matches 14 as @a[distance=..36,%s,limit=3,sort=random] at @s run function %s/p2/seed/plant" % (SURV, B),
        "execute if score @s rpg_l2_t matches 32.. run function %s/free" % FIGHT,
    ])
    wr.w("p2/seed/plant", store_pos_xz() + [
        "data modify storage rpg:lub_m m.r set value 3",
        "data modify storage rpg:lub_m m.t set value 40",
        "summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.seed\",\"rpg.lub.sd_new\"]}",
        "scoreboard players set @e[tag=rpg.lub.sd_new] rpg_lub_t 40",
        "tag @e[tag=rpg.lub.sd_new] remove rpg.lub.sd_new",
        "execute as @e[%s,limit=1] at @s run function %s/fx/seed/throw with storage rpg:lub_m m" % (UNIT, LUF),
        "function %s/fx/warn_circle with storage rpg:lub_m m" % LUF,
    ])
    wr.w("p2/seed/tick_one", [
        "scoreboard players remove @s rpg_lub_t 1",
        "execute if score @s rpg_lub_t matches 1.. run return 0",
    ] + store_pos_xz() + [
        "function %s/fx/seed/burst with storage rpg:lub_m m" % LUF,
        "tag @s remove rpg.lub.seed",
        "tag @s add rpg.lub.cloud",
        "scoreboard players set @s rpg_lub_t 100",
    ])
    wr.w("p2/cloud/tick_one", [
        "scoreboard players remove @s rpg_lub_t 1",
    ] + every_n(20, "@s rpg_lub_t") + [
        "execute if score #m %s matches 0 as @a[distance=..3,%s] run function %s/p2/cloud/hit" % (O, SURV, B),
        "execute if score @s rpg_lub_t matches ..0 run kill @s",
    ])
    wr.w("p2/cloud/hit", [
        boss_dmg_player(3, "minecraft:magic"),
        "effect give @s minecraft:poison 3 0 true",
    ])


def build_stage2_fruits(wr):
    # ---- 七罪果：进入二阶段挂 6 颗青果，每 25s（500 刻）熟 1 颗，8s（160 刻）后落地放领主普通技
    # 成熟期 3 下近战/弓箭可打掉 → 取消招式 + 树硬直 2s（40 刻）；六颗用完重新结果；失乐园时全部坠落（0.5x）
    wr.w("p2/fruit/init", [
        "scoreboard players set #fbag %s 252" % O,
        "scoreboard players set #fruit_t %s 500" % O,
        "scoreboard players set #ripe_lord %s 0" % O,
        "scoreboard players set #ripe_t %s 0" % O,
        "kill @e[tag=rpg.lub.fruit_hit]",
        "kill @e[type=minecraft:marker,tag=rpg.lub.fdrop]",
        "function %s/fruit/grow" % LUF,
    ])

    # 从 #fbag 抽一颗未用过的罪果 → #f_pick
    wr.w("p2/fruit/draw", [
        "execute unless score #fbag %s matches 1.. run scoreboard players set #fbag %s 252" % (O, O),
        "scoreboard players set #f_pick %s 0" % O,
        "scoreboard players set #tries %s 0" % O,
        "function %s/p2/fruit/draw_try" % B,
        "execute if score #f_pick %s matches 0 run function %s/p2/fruit/draw_scan" % (O, B),
        "function %s/p2/fruit/draw_commit" % B,
    ])
    wr.w("p2/fruit/draw_try", [
        "execute if score #f_pick %s matches 2..7 run return 0" % O,
        "scoreboard players add #tries %s 1" % O,
        "execute if score #tries %s matches 13.. run return 0" % O,
        "execute store result score #cand %s run random value 2..7" % O,
        "function %s/p2/fruit/check_bit" % B,
        "execute if score #has_bit %s matches 1 run return run scoreboard players operation #f_pick %s = #cand %s" % (O, O, O),
        "function %s/p2/fruit/draw_try" % B,
    ])
    fscan = []
    for n in range(2, 8):
        fscan += [
            "execute if score #f_pick %s matches 0 run scoreboard players set #cand %s %d" % (O, O, n),
            "execute if score #f_pick %s matches 0 run function %s/p2/fruit/check_bit" % (O, B),
            "execute if score #f_pick %s matches 0 if score #has_bit %s matches 1 run scoreboard players set #f_pick %s %d" % (O, O, O, n),
        ]
    wr.w("p2/fruit/draw_scan", fscan)
    fchk = ["scoreboard players set #has_bit %s 0" % O]
    for n in range(2, 8):
        bit = 1 << n
        fchk += [
            "execute if score #cand %s matches %d run scoreboard players operation #t %s = #fbag %s" % (O, n, O, O),
            "execute if score #cand %s matches %d run scoreboard players set #k %s %d" % (O, n, O, bit),
            "execute if score #cand %s matches %d run scoreboard players operation #t %s /= #k %s" % (O, n, O, O),
            "execute if score #cand %s matches %d run scoreboard players set #k %s 2" % (O, n, O),
            "execute if score #cand %s matches %d run scoreboard players operation #t %s %%= #k %s" % (O, n, O, O),
            "execute if score #cand %s matches %d if score #t %s matches 1 run scoreboard players set #has_bit %s 1" % (O, n, O, O),
        ]
    wr.w("p2/fruit/check_bit", fchk)
    fcom = [
        "execute if score #f_pick %s matches %d run scoreboard players remove #fbag %s %d" % (O, n, O, 1 << n)
        for n in range(2, 8)
    ]
    wr.w("p2/fruit/draw_commit", fcom)

    # 每刻推进七罪果状态（at 战场中心）
    wr.w("p2/fruit/tick", [
        "execute if entity @e[%s,tag=rpg.lu2f.morph] run return 0" % UNIT,
        "execute if score #ripe_lord %s matches 2..7 run return run function %s/p2/fruit/ripe_tick" % (O, B),
        "scoreboard players remove #fruit_t %s 1" % O,
        "execute if score #fruit_t %s matches ..0 run function %s/p2/fruit/ripen_next" % (O, B),
    ])
    wr.w("p2/fruit/ripen_next", [
        "function %s/p2/fruit/draw" % B,
        "scoreboard players operation #ripe_lord %s = #f_pick %s" % (O, O),
        "scoreboard players set #ripe_t %s 160" % O,
        "execute store result storage rpg:lub_m m.lord int 1 run scoreboard players get #ripe_lord %s" % O,
        "function %s/fruit/ripen with storage rpg:lub_m m" % LUF,
        "execute as @e[%s,distance=..%d] run function %s/say/u08 with storage rpg:lub_m m" % (REAL_P, BAR_RANGE, LUF),
        "function %s/vo/l07" % B,
        "# 生成可受击的罪果跟随碰撞体（支持近战与弓箭，3 下打掉）",
        "kill @e[tag=rpg.lub.fruit_hit]",
        "execute at @e[%s,limit=1] positioned ~2.5 ~3.5 ~ run summon minecraft:slime ~ ~ ~ "
        "{Size:2,NoAI:1b,NoGravity:1b,Silent:1b,PersistenceRequired:1b,Health:100f,"
        "Tags:[\"rpg.lub.fruit_hit\",\"rpg.lub.mob\"],"
        "attributes:[{id:\"minecraft:max_health\",base:100f}],"
        "active_effects:[{id:\"minecraft:invisibility\",duration:-1,amplifier:0,show_particles:0b}]}" % UNIT,
        "scoreboard players operation @e[tag=rpg.lub.fruit_hit] rpg_luf_lord = #ripe_lord %s" % O,
        "scoreboard players set @e[tag=rpg.lub.fruit_hit] rpg_lub_hp 0",
    ])
    wr.w("p2/fruit/ripe_tick", [
        "# 碰撞体跟随前端树冠上的罪果显示实体（tag=rpg.luf.fruit, rpg_luf_lord=#ripe_lord）；无显示实体时悬停在树冠旁",
        "execute as @e[tag=rpg.lub.fruit_hit,limit=1] run function %s/p2/fruit/follow" % B,
        "execute as @e[tag=rpg.lub.fruit_hit,limit=1] run function %s/p2/fruit/check_hit" % B,
        "execute unless score #ripe_lord %s matches 2..7 run return 0" % O,
        "scoreboard players remove #ripe_t %s 1" % O,
        "execute if score #ripe_t %s matches 40 run function %s/p2/fruit/mark_drop" % (O, B),
        "execute if score #ripe_t %s matches ..0 run function %s/p2/fruit/land" % (O, B),
    ])
    wr.w("p2/fruit/follow", [
        "scoreboard players set #ff %s 0" % O,
        "execute as @e[tag=rpg.luf.fruit] if score @s rpg_luf_lord = #ripe_lord %s at @s run function %s/p2/fruit/tp_hit" % (O, B),
        "execute if score #ff %s matches 0 at @e[%s,limit=1] positioned ~2.5 ~3.5 ~ run tp @s ~ ~ ~" % (O, UNIT),
    ])
    wr.w("p2/fruit/tp_hit", [
        "scoreboard players set #ff %s 1" % O,
        "tp @e[tag=rpg.lub.fruit_hit,limit=1] ~ ~ ~",
    ])
    wr.w("p2/fruit/check_hit", [
        "execute store result score #ht %s run data get entity @s HurtTime 1" % O,
        "execute if score #ht %s matches 0 run return run tag @s remove rpg.lub.f_cd" % O,
        "execute if entity @s[tag=rpg.lub.f_cd] run return 0",
        "tag @s add rpg.lub.f_cd",
        "data merge entity @s {Health:100f}",
        "scoreboard players add @s rpg_lub_hp 1",
        "execute if score @s rpg_lub_hp matches 3.. run function %s/p2/fruit/burst" % B,
    ])
    wr.w("p2/fruit/burst", [
        "# 3 下打掉：取消罪果招式，并让知善恶树硬直 2 秒（40 刻）",
        "execute store result storage rpg:lub_m m.lord int 1 run scoreboard players get #ripe_lord %s" % O,
        "function %s/fruit/burst with storage rpg:lub_m m" % LUF,
        "scoreboard players set #ripe_lord %s 0" % O,
        "scoreboard players set #ripe_t %s 0" % O,
        "scoreboard players set #fruit_t %s 500" % O,
        "kill @e[type=minecraft:marker,tag=rpg.lub.fdrop]",
        "execute as @e[%s,limit=1] run function %s/p2/stagger" % (UNIT, B),
        "execute if score #fbag %s matches ..0 run function %s/p2/fruit/regrow" % (O, B),
        "tp @s ~ -256 ~",
        "kill @s",
    ])
    wr.w("p2/stagger", [
        "# 树硬直 2 秒（不打断正在释放的失乐园）",
        "execute unless score @s rpg_l2_sk matches 6 run function %s/cancel" % FIGHT,
        "scoreboard players set @s rpg_lub_stag 40",
        "function %s/hold" % FIGHT,
    ])
    wr.w("p2/fruit/regrow", [
        "scoreboard players set #fbag %s 252" % O,
        "function %s/fruit/grow" % LUF,
    ])
    wr.w("p2/fruit/mark_drop", [
        "kill @e[type=minecraft:marker,tag=rpg.lub.fdrop]",
        "execute if entity @a[distance=..50,%s] at @a[distance=..50,%s,limit=1,sort=random] run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.fdrop\"]}" % (SURV, SURV),
        "execute unless entity @e[type=minecraft:marker,tag=rpg.lub.fdrop] at @e[%s,limit=1] positioned ~5 ~ ~ run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.fdrop\"]}" % UNIT,
        "execute as @e[type=minecraft:marker,tag=rpg.lub.fdrop,limit=1] at @s run function %s/p2/fruit/warn_drop" % B,
    ])
    wr.w("p2/fruit/warn_drop", store_pos_xz() + [
        "data modify storage rpg:lub_m m.r set value 5",
        "data modify storage rpg:lub_m m.t set value 40",
        "function %s/fx/warn_circle with storage rpg:lub_m m" % LUF,
    ])
    wr.w("p2/fruit/land", [
        "kill @e[tag=rpg.lub.fruit_hit]",
        "execute unless entity @e[type=minecraft:marker,tag=rpg.lub.fdrop] at @e[%s,limit=1] positioned ~4 ~ ~ run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.fdrop\"]}" % UNIT,
        "execute as @e[type=minecraft:marker,tag=rpg.lub.fdrop,limit=1] at @s run function %s/p2/fruit/land_at" % B,
        "kill @e[type=minecraft:marker,tag=rpg.lub.fdrop]",
        "scoreboard players set #ripe_lord %s 0" % O,
        "scoreboard players set #ripe_t %s 0" % O,
        "scoreboard players set #fruit_t %s 500" % O,
        "execute if score #fbag %s matches ..0 run function %s/p2/fruit/regrow" % (O, B),
    ])
    wr.w("p2/fruit/land_at", store_pos_xz() + [
        "execute store result storage rpg:lub_m m.lord int 1 run scoreboard players get #ripe_lord %s" % O,
        "function %s/fruit/drop with storage rpg:lub_m m" % LUF,
        "scoreboard players set #borrow_pct %s 100" % O,
        "scoreboard players operation #pick_lord %s = #ripe_lord %s" % (O, O),
        "execute as @e[%s,limit=1] run function %s/borrow/dispatch_p2" % (UNIT, B),
        "scoreboard players set #borrow_pct %s 0" % O,
    ])

    # ---- 失乐园：所有还挂在树上的罪果同时坠落（伤害减半 0.5x），之后重新结果
    offsets = {2: (6, 0), 3: (-6, 0), 4: (0, 6), 5: (0, -6), 6: (5, 5), 7: (-5, -5)}
    drop_all = [
        "kill @e[tag=rpg.lub.fruit_hit]",
        "kill @e[type=minecraft:marker,tag=rpg.lub.fdrop]",
        "scoreboard players set #borrow_pct %s 50" % O,
    ]
    for lord, (ox, oz) in offsets.items():
        drop_all += [
            "scoreboard players set #cand %s %d" % (O, lord),
            "function %s/p2/fruit/check_bit" % B,
            "execute if score #ripe_lord %s matches %d run scoreboard players set #has_bit %s 1" % (O, lord, O),
            "execute if score #has_bit %s matches 1 at @s positioned ~%d ~ ~%d run function %s/p2/fruit/drop_half_%d" % (O, ox, oz, B, lord),
        ]
        wr.w("p2/fruit/drop_half_%d" % lord, [
            "summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.fdrop\"]}",
            "execute as @e[type=minecraft:marker,tag=rpg.lub.fdrop,limit=1] at @s run function %s/p2/fruit/drop_half_go_%d" % (B, lord),
            "kill @e[type=minecraft:marker,tag=rpg.lub.fdrop]",
        ])
        wr.w("p2/fruit/drop_half_go_%d" % lord, store_pos_xz() + [
            "data modify storage rpg:lub_m m.lord set value %d" % lord,
            "function %s/fruit/drop with storage rpg:lub_m m" % LUF,
            "scoreboard players set #pick_lord %s %d" % (O, lord),
            "execute as @e[%s,limit=1] run function %s/borrow/dispatch_p2" % (UNIT, B),
        ])
    drop_all += [
        "scoreboard players set #borrow_pct %s 0" % O,
        "scoreboard players set #ripe_lord %s 0" % O,
        "scoreboard players set #ripe_t %s 0" % O,
        "scoreboard players set #fruit_t %s 500" % O,
        "function %s/p2/fruit/regrow" % B,
    ]
    wr.w("p2/fruit/drop_all_half", drop_all)

    # ---- 二阶段子实体总每刻调度（毒刺藤、毒刺弹、低语者、跃叶、腐化种子、毒雾、七罪果、树硬直、米迦勒 2 破绽计时）
    wr.w("p2/tick_sub", [
        "execute if entity @e[tag=rpg.lub.qvine,limit=1] as @e[tag=rpg.lub.qvine] at @s run function %s/p2/qvine/tick_one" % B,
        "execute if entity @e[type=minecraft:armor_stand,tag=rpg.lub.qv_root,limit=1] as @e[type=minecraft:armor_stand,tag=rpg.lub.qv_root] run function %s/p2/qvine/root_check" % B,
        "execute if entity @e[type=minecraft:marker,tag=rpg.lub.quill,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.quill] at @s run function %s/p2/quill/step" % B,
        "execute if entity @e[tag=rpg.lub.whisp,limit=1] as @e[tag=rpg.lub.whisp] at @s run function %s/p2/whisperer/tick_one" % B,
        "execute if entity @e[tag=rpg.lub.w_rig,limit=1] as @e[tag=rpg.lub.w_rig] run function %s/p2/whisperer/rig_sync" % B,
        "execute if entity @e[tag=rpg.lub.leap,limit=1] as @e[tag=rpg.lub.leap] at @s run function %s/p2/leaper/tick_one" % B,
        "execute if entity @e[tag=rpg.lub.l_rig,limit=1] as @e[tag=rpg.lub.l_rig] run function %s/p2/leaper/rig_sync" % B,
        "execute if entity @e[type=minecraft:marker,tag=rpg.lub.seed,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.seed] at @s run function %s/p2/seed/tick_one" % B,
        "execute if entity @e[type=minecraft:marker,tag=rpg.lub.cloud,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.cloud] at @s run function %s/p2/cloud/tick_one" % B,
        "function %s/p2/fruit/tick" % B,
    ])

    # ---- 二阶段失乐园收尾回调（检测米迦勒虚影 2）
    wr.w("p2/ult_done", [
        "execute unless entity @s[tag=rpg.lub.m2_pend] run return 0",
        "tag @s remove rpg.lub.m2_pend",
        "function %s/michael/appear {n:2}" % LUF,
    ])


def build(wr):
    build_stage1(wr)
    build_stage2_skills(wr)
    build_stage2_fruits(wr)
