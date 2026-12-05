# -*- coding: utf-8 -*-
"""路西法终战 · 三阶段「撒旦（侵染之心）」完整玩法逻辑（生命 1000）。

招式与机制：
  1. 爬行追猎（普攻）：贴地追击、前肢扑击（9 伤），每 10 刻留下持续 8 秒的侵染痕（踩上缓慢）。
  2. 裂隙伏击：场上开 3 道可打碎的虚空裂隙（存在 10s），各涌出随机七柱罪仆（1 名，遵循罪仆上限 4）
               与 2 只末影螨（遵循末影螨上限 10）；打碎提前关闭。
  3. 闪现：钻入裂隙，1.5s 后从另一道裂隙或最远玩家身后爬出，提前 1s 预警，出来即扑击（9 伤）。
  4. 侵染蔓延：6s 内由中心外扩到半径 12，站立其上每秒 2 伤，随后退去。
  5. 七罪合奏（大招）：血量 750/500/250 或时钟 50s（1000 刻）触发；三组两两合奏
     （血海 2+5、静默之宴 3+4、金色朝圣 6+7），间隔 3s（60 刻），全额伤害 + 契约联动；
     首次 L14；第三次合奏（血量 250）召唤米迦勒虚影 3（打断第二段 + 直接造成 60 伤）；
     合奏结束后进入 4s 消化破绽（受到伤害 x2 + U11）。
  6. 真实与虚妄：钻入裂隙后从 3 处同时爬出 1 真身（shadow_on）+ 2 虚妄分身（summon_clone，无影）；
     击中虚妄分身立刻炸开（truth/pop）并反伤 6；首次 L15 + U10。
  7. 金苹果的诱惑：每 60s（1200 刻）在场边落下一枚金苹果（U09，首次 L16），捡起 15s 伤害 +40%
     且魔化 +10（签了七罪契约者再 +10）；20s（400 刻）无人捡起化成虚空斑。
"""

import rpg_ui_style as ui
from lucifer_final_lib import (
    ALL_SERVANTS, B, BAR_RANGE, CAP_MITE, CAP_PUDDLE, CAP_SERVANT, DUET_PAIRS,
    GUARD, LUF, MAX, O, REAL_P, SURV, UNIT, boss_dmg_player, every_n,
    spawn_rig_lines, store_pos_xz,
)


def _anim(clip):
    return "execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:satan_heart/anim/%s" % clip


def build(wr):
    # ---- VO 一次触发封装（L14/L15/L16）
    for lid in ("L14", "L15", "L16"):
        low = lid.lower()
        wr.w("vo/%s" % low, [
            "execute if score #vo_%s %s matches 1 run return 0" % (low, O),
            "scoreboard players set #vo_%s %s 1" % (low, O),
            "function %s/vo/say {id:\"%s\"}" % (LUF, lid),
        ])

    # ---- 三阶段生成（由 #rpg:lufinal/cut_end B 或调试指令调用，at 坑心）
    wr.w("stage/begin3", [
        "# 生成三阶段「撒旦（侵染之心）」载体与前端模型占位/正式 rig（at 战场中心）",
        "execute as @e[%s] run function %s/clear_unit" % (UNIT, B),
        "execute as @e[tag=rpg.lub.rig] run function %s/clear_unit" % B,
        "summon minecraft:vindicator ~ ~1 ~ {Tags:[\"rpg.lub\",\"rpg.demon\",\"rpg.lu.phase3\",\"rpg.lub.s3\",\"rpg.lub.new\"],"
        "Silent:1b,PersistenceRequired:1b,"
        "CustomName:[{\"text\":\"[终战]\",\"color\":\"%s\",\"bold\":true,\"italic\":false},{\"text\":\"撒旦\",\"color\":\"%s\",\"bold\":false,\"italic\":false}],"
        "Health:%df,active_effects:[{id:\"minecraft:invisibility\",duration:-1,amplifier:0,show_particles:0b}],"
        "attributes:[{id:\"minecraft:max_health\",base:%df},{id:\"minecraft:attack_damage\",base:0f},"
        "{id:\"minecraft:armor\",base:10f},{id:\"minecraft:movement_speed\",base:0.30f},"
        "{id:\"minecraft:follow_range\",base:64f},{id:\"minecraft:knockback_resistance\",base:0.7f},"
        "{id:\"minecraft:scale\",base:2.4f}],drop_chances:{mainhand:0f,offhand:0f}}"
        % (ui.WARN, ui.BROADCAST_NAME, MAX, MAX),
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_h %d" % (UNIT, MAX),
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_dm_lord 1" % UNIT,
        "scoreboard players set @e[%s,tag=rpg.lub.new] %s 3" % (UNIT, O),
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_c 0" % UNIT,
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_st 0" % UNIT,
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_sk 0" % UNIT,
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_t 0" % UNIT,
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_cd 50" % UNIT,
        "scoreboard players set @e[%s,tag=rpg.lub.new] rpg_lub_mc 35" % UNIT,
        "execute as @e[%s,tag=rpg.lub.new,limit=1] run function %s/refill" % (UNIT, B),
        "tag @e[%s,tag=rpg.lub.new] add rpg.lub.hp" % UNIT,
        "tag @e[%s,tag=rpg.lub.new] remove rpg.lub.new" % UNIT,
    ] + spawn_rig_lines("rpg:satan_heart/summon", "rpg.lub.rig", invuln=True) + [
        _anim("emerge"),
        "scoreboard players set #fight %s 1" % O,
        "scoreboard players set #stage %s 3" % O,
        "scoreboard players set #empty %s 0" % O,
        "scoreboard players set #wipe_t %s 0" % O,
        "scoreboard players set #borrow_pct %s 0" % O,
        "scoreboard players set #keep_pos %s 0" % O,
        "scoreboard players set #duet_n %s 0" % O,
        "scoreboard players set #duet_rot %s 0" % O,
        "scoreboard players set #apple_t %s 1200" % O,
        "scoreboard players set #truth_t %s 0" % O,
        "scoreboard players set #m3_cancel %s 0" % O,
        "scoreboard players set #s3_rot %s 0" % O,
        "bossbar set rpg:lucifer_boss name {\"text\":\"撒旦 · 侵染之心\",\"color\":\"%s\"}" % ui.WARN,
        "bossbar set rpg:lucifer_boss max %d" % MAX,
        "bossbar set rpg:lucifer_boss value %d" % MAX,
        "bossbar set rpg:lucifer_boss visible true",
        "function %s/bar/stage {n:3}" % LUF,
    ])

    # ---- 三阶段本体每刻（as/at 撒旦载体）
    wr.w("p3/tick", [
        "# 同步模型 rig 位置与朝向",
        "tp @e[tag=rpg.lub.rig,limit=1] ~ ~ ~ ~ 0",
        "scoreboard players add @s rpg_lub_c 1",
        "execute if score @s rpg_lub_st matches 1 run return run function %s/p3/skill_tick" % B,
        "execute if score @s rpg_lub_st matches 2 run return run function %s/p3/digest/tick" % B,
        "# 空闲爬行：每 10 刻留下侵染痕（持续 8 秒，踩上去缓慢）",
    ] + every_n(10, "#tick %s" % O) + [
        "execute if score #m %s matches 0 run function %s/p3/trail/drop" % (O, B),
        "execute if score @s rpg_lub_mc matches 1.. run scoreboard players remove @s rpg_lub_mc 1",
        "execute if score @s rpg_lub_cd matches 1.. run scoreboard players remove @s rpg_lub_cd 1",
        "# 优先检查七罪合奏大招血线（750 / 500 / 250）或时钟 50s（1000 刻）",
        "scoreboard players set #ult %s 0" % O,
        "execute if score @s rpg_lub_h matches ..750 unless entity @s[tag=rpg.lub.u1] run scoreboard players set #ult %s 1" % O,
        "execute if score @s rpg_lub_h matches ..500 unless entity @s[tag=rpg.lub.u2] run scoreboard players set #ult %s 2" % O,
        "execute if score @s rpg_lub_h matches ..250 unless entity @s[tag=rpg.lub.u3] run scoreboard players set #ult %s 3" % O,
        "execute if score #ult %s matches 0 if score @s rpg_lub_c matches 1000.. run scoreboard players set #ult %s 9" % (O, O),
        "execute if score #ult %s matches 1.. run return run function %s/p3/duet/start" % (O, B),
        "# 近战扑击",
        "execute if score @s rpg_lub_mc matches ..0 if entity @a[distance=..4.5,%s] run return run function %s/p3/pounce/start" % (SURV, B),
        "# 轮换主动招式",
        "execute if score @s rpg_lub_cd matches ..0 if entity @a[distance=..58,%s] run function %s/p3/pick" % (SURV, B),
    ])

    wr.w("p3/skill_tick", [
        "scoreboard players add @s rpg_lub_t 1",
        "execute if score @s rpg_lub_sk matches 31 run return run function %s/p3/pounce/tick" % B,
        "execute if score @s rpg_lub_sk matches 32 run return run function %s/p3/rift/tick" % B,
        "execute if score @s rpg_lub_sk matches 33 run return run function %s/p3/blink/tick" % B,
        "execute if score @s rpg_lub_sk matches 34 run return run function %s/p3/corrupt/tick" % B,
        "execute if score @s rpg_lub_sk matches 35 run return run function %s/p3/duet/tick" % B,
        "execute if score @s rpg_lub_sk matches 36 run return run function %s/p3/truth/tick" % B,
        "function %s/p3/free" % B,
    ])

    wr.w("p3/free", [
        "scoreboard players set @s rpg_lub_st 0",
        "scoreboard players set @s rpg_lub_sk 0",
        "scoreboard players set @s rpg_lub_t 0",
        "data merge entity @s {NoAI:0b,Invulnerable:0b}",
        _anim("walk"),
    ])

    wr.w("p3/pick", [
        "scoreboard players set @s rpg_lub_cd 80",
        "scoreboard players add #s3_rot %s 1" % O,
        "execute if score #s3_rot %s matches 4.. run scoreboard players set #s3_rot %s 0" % (O, O),
        "execute if score #s3_rot %s matches 0 run return run function %s/p3/rift/start" % (O, B),
        "execute if score #s3_rot %s matches 1 run return run function %s/p3/blink/start" % (O, B),
        "execute if score #s3_rot %s matches 2 run return run function %s/p3/corrupt/start" % (O, B),
        "function %s/p3/truth/start" % B,
    ])

    # ---- 1) 爬行追猎（侵染痕 + 扑击 sk=31）
    wr.w("p3/trail/drop", [
        "function %s/fx/crawl_trail" % LUF,
        "summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.trail\",\"rpg.lub.tr_new\"]}",
        "scoreboard players set @e[tag=rpg.lub.tr_new] rpg_lub_t 160",
        "tag @e[tag=rpg.lub.tr_new] remove rpg.lub.tr_new",
    ])
    wr.w("p3/trail/tick_one", [
        "scoreboard players remove @s rpg_lub_t 1",
    ] + every_n(10, "@s rpg_lub_t") + [
        "execute if score #m %s matches 0 as @a[distance=..1.8,%s] run effect give @s minecraft:slowness 2 1 true" % (O, SURV),
        "execute if score @s rpg_lub_t matches ..0 run kill @s",
    ])
    wr.w("p3/pounce/start", [
        "scoreboard players set @s rpg_lub_st 1",
        "scoreboard players set @s rpg_lub_sk 31",
        "scoreboard players set @s rpg_lub_t 0",
        "scoreboard players set @s rpg_lub_mc 50",
        "data merge entity @s {NoAI:1b}",
        _anim("pounce"),
        "execute as @a[distance=..8,%s,limit=1,sort=nearest] run function %s/p3/pounce/warn_tgt" % (SURV, B),
    ])
    wr.w("p3/pounce/warn_tgt", store_pos_xz() + [
        "function %s/fx/pounce/warn with storage rpg:lub_m m" % LUF,
    ])
    wr.w("p3/pounce/tick", [
        "execute if score @s rpg_lub_t matches 10 run function %s/p3/pounce/hit" % B,
        "execute if score @s rpg_lub_t matches 22.. run function %s/p3/free" % B,
    ])
    wr.w("p3/pounce/hit", [
        "execute facing entity @a[distance=..12,%s,limit=1,sort=nearest] feet run tp @s ^ ^ ^2.2 ~ 0" % SURV,
    ] + store_pos_xz() + [
        "function %s/fx/pounce/hit with storage rpg:lub_m m" % LUF,
        "execute as @a[distance=..3.4,%s] run function %s/p3/pounce/dmg" % (SURV, B),
    ])
    wr.w("p3/pounce/dmg", [boss_dmg_player(9, "minecraft:mob_attack")])

    # ---- 2) 裂隙伏击（sk=32）：3 道可击碎裂隙（存在 10s），各涌出随机七柱罪仆（上限 4）与 2 只末影螨（上限 10）
    wr.w("p3/rift/start", [
        "execute store result score #ns %s if entity @e[tag=rpg.lub.unit]" % O,
        "execute store result score #nm %s if entity @e[tag=rpg.lub.mite]" % O,
        "execute if score #ns %s matches %d.. if score #nm %s matches %d.. run return run function %s/p3/corrupt/start"
        % (O, CAP_SERVANT, O, CAP_MITE, B),
        "scoreboard players set @s rpg_lub_st 1",
        "scoreboard players set @s rpg_lub_sk 32",
        "scoreboard players set @s rpg_lub_t 0",
        "data merge entity @s {NoAI:1b}",
        _anim("burrow"),
    ])
    wr.w("p3/rift/tick", [
        "execute if score @s rpg_lub_t matches 12 at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function %s/p3/rift/open3" % B,
        "execute if score @s rpg_lub_t matches 28.. run function %s/p3/free" % B,
    ])
    wr.w("p3/rift/open3", [
        "execute positioned ~14 ~ ~4 run function %s/p3/rift/open_one" % B,
        "execute positioned ~-12 ~ ~10 run function %s/p3/rift/open_one" % B,
        "execute positioned ~-2 ~ ~-15 run function %s/p3/rift/open_one" % B,
    ])
    wr.w("p3/rift/open_one", [
        "scoreboard players add #rid %s 1" % O,
        "summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.rift_mk\",\"rpg.lub.r_new\"]}",
        "summon minecraft:slime ~ ~ ~ {Size:2,NoAI:1b,NoGravity:1b,Silent:1b,PersistenceRequired:1b,Health:40f,"
        "Tags:[\"rpg.lub.rift\",\"rpg.lub.mob\",\"rpg.lub.r_new\"],"
        "attributes:[{id:\"minecraft:max_health\",base:40f}],"
        "active_effects:[{id:\"minecraft:invisibility\",duration:-1,amplifier:0,show_particles:0b}]}",
        "scoreboard players operation @e[tag=rpg.lub.r_new] rpg_lub_id = #rid %s" % O,
        "scoreboard players set @e[tag=rpg.lub.r_new] rpg_lub_t 200",
        "tag @e[tag=rpg.lub.r_new] remove rpg.lub.r_new",
        "execute as @e[type=minecraft:marker,tag=rpg.lub.rift_mk,limit=1,sort=nearest] at @s run function %s/p3/rift/fx_open" % B,
        "# 每道涌出 1 名七柱随机罪仆（遵循上限 4）与 2 只末影螨（遵循上限 10）",
        "function %s/p3/rift/spawn_servant" % B,
        "function %s/p3/rift/spawn_mite" % B,
        "function %s/p3/rift/spawn_mite" % B,
    ])
    wr.w("p3/rift/fx_open", store_pos_xz() + [
        "execute store result storage rpg:lub_m m.id int 1 run scoreboard players get @s rpg_lub_id",
        "function %s/fx/rift/open with storage rpg:lub_m m" % LUF,
    ])
    # 七柱随机罪仆（35 个随机抽 1，严格遵守上限 4）
    flat_serv = [(slug, sp) for slug, sps in ALL_SERVANTS for sp in sps]
    sv_lines = [
        "execute store result score #ns %s if entity @e[tag=rpg.lub.unit]" % O,
        "execute if score #ns %s matches %d.. run return 0" % (O, CAP_SERVANT),
        "execute store result score #rs %s run random value 1..%d" % (O, len(flat_serv)),
    ]
    for idx, (slug, sp) in enumerate(flat_serv, 1):
        sv_lines.append("execute if score #rs %s matches %d run function rpg:minion/summon/%s/%s" % (O, idx, slug, sp))
    sv_lines.append("tag @e[tag=rpg.demon.minion,tag=!rpg.lub.unit,distance=..3,limit=1,sort=nearest] add rpg.lub.unit")
    wr.w("p3/rift/spawn_servant", sv_lines)
    wr.w("p3/rift/spawn_mite", [
        "execute store result score #nm %s if entity @e[tag=rpg.lub.mite]" % O,
        "execute if score #nm %s matches %d.. run return 0" % (O, CAP_MITE),
        "summon minecraft:endermite ~ ~ ~ {PersistenceRequired:1b,Health:12f,"
        "Tags:[\"rpg.lub.mite\",\"rpg.lub.mob\"],"
        "attributes:[{id:\"minecraft:max_health\",base:12f},{id:\"minecraft:attack_damage\",base:3f}]}",
    ])
    wr.w("p3/rift/tick_mk", [
        "# 每道裂隙的守护标记（as/at rpg.lub.rift_mk）：若对应碰撞体被打碎或寿命到期，立刻关闭裂隙",
        "scoreboard players remove @s rpg_lub_t 1",
        "scoreboard players operation #cid %s = @s rpg_lub_id" % O,
        "scoreboard players set #found %s 0" % O,
        "execute as @e[tag=rpg.lub.rift] if score @s rpg_lub_id = #cid %s run scoreboard players set #found %s 1" % (O, O),
        "execute if score #found %s matches 0 run return run function %s/p3/rift/close_mk" % (O, B),
        "execute if score @s rpg_lub_t matches ..0 run return run function %s/p3/rift/expire_mk" % B,
    ])
    wr.w("p3/rift/expire_mk", [
        "execute as @e[tag=rpg.lub.rift] if score @s rpg_lub_id = #cid %s run tp @s ~ -256 ~" % O,
        "execute as @e[tag=rpg.lub.rift] if score @s rpg_lub_id = #cid %s run kill @s" % O,
        "function %s/p3/rift/close_mk" % B,
    ])
    wr.w("p3/rift/close_mk", [
        "execute store result storage rpg:lub_m m.id int 1 run scoreboard players get @s rpg_lub_id",
        "function %s/fx/rift/close with storage rpg:lub_m m" % LUF,
        "kill @s",
    ])

    # ---- 3) 闪现（sk=33）：钻入裂隙 → 1.5s（30 刻）后从裂隙或最远玩家身后爬出并扑击（提前 1s 预警）
    wr.w("p3/blink/start", [
        "scoreboard players set @s rpg_lub_st 1",
        "scoreboard players set @s rpg_lub_sk 33",
        "scoreboard players set @s rpg_lub_t 0",
        "function %s/fx/blink/out" % LUF,
        _anim("burrow"),
        "data merge entity @s {NoAI:1b,Invulnerable:1b}",
        "kill @e[type=minecraft:marker,tag=rpg.lub.btgt]",
        "# 目标优先选最远玩家身后 3 格，若无则选场上裂隙或坑心",
        "execute if entity @a[distance=..58,%s] at @a[distance=..58,%s,limit=1,sort=furthest] rotated as @a[distance=..58,%s,limit=1,sort=furthest] positioned ^ ^ ^-3 run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.btgt\"]}"
        % (SURV, SURV, SURV),
        "execute unless entity @e[type=minecraft:marker,tag=rpg.lub.btgt] if entity @e[type=minecraft:marker,tag=rpg.lub.rift_mk] at @e[type=minecraft:marker,tag=rpg.lub.rift_mk,limit=1,sort=random] run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.btgt\"]}",
        "execute unless entity @e[type=minecraft:marker,tag=rpg.lub.btgt] at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.btgt\"]}",
    ])
    wr.w("p3/blink/tick", [
        "execute if score @s rpg_lub_t matches 10 as @e[type=minecraft:marker,tag=rpg.lub.btgt,limit=1] at @s run function %s/p3/blink/warn" % B,
        "execute if score @s rpg_lub_t matches 30 run function %s/p3/blink/emerge" % B,
        "execute if score @s rpg_lub_t matches 44.. run function %s/p3/free" % B,
    ])
    wr.w("p3/blink/warn", store_pos_xz() + [
        "data modify storage rpg:lub_m m.r set value 3",
        "data modify storage rpg:lub_m m.t set value 20",
        "function %s/fx/warn_circle with storage rpg:lub_m m" % LUF,
        "function %s/fx/pounce/warn with storage rpg:lub_m m" % LUF,
    ])
    wr.w("p3/blink/emerge", [
        "execute if entity @e[type=minecraft:marker,tag=rpg.lub.btgt] run tp @s @e[type=minecraft:marker,tag=rpg.lub.btgt,limit=1]",
        "kill @e[type=minecraft:marker,tag=rpg.lub.btgt]",
        "data merge entity @s {Invulnerable:0b}",
        "tp @e[tag=rpg.lub.rig,limit=1] ~ ~ ~ ~ 0",
    ] + store_pos_xz() + [
        "function %s/fx/blink/in with storage rpg:lub_m m" % LUF,
        _anim("emerge"),
        _anim("pounce"),
        "function %s/fx/pounce/hit with storage rpg:lub_m m" % LUF,
        "execute as @a[distance=..3.6,%s] run function %s/p3/pounce/dmg" % (SURV, B),
    ])

    # ---- 4) 侵染蔓延（sk=34）：6s 内由自身外扩到半径 12，站立每秒 2 伤，之后退去
    wr.w("p3/corrupt/start", [
        "scoreboard players set @s rpg_lub_st 1",
        "scoreboard players set @s rpg_lub_sk 34",
        "scoreboard players set @s rpg_lub_t 0",
        "data merge entity @s {NoAI:1b}",
        "kill @e[type=minecraft:marker,tag=rpg.lub.corrupt_c]",
        "summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.corrupt_c\"]}",
        "function %s/fx/corrupt/start {r:12}" % LUF,
    ])
    wr.w("p3/corrupt/tick", [
        "execute if score @s rpg_lub_t matches 20 at @e[type=minecraft:marker,tag=rpg.lub.corrupt_c,limit=1] as @a[distance=..3,%s] run function %s/p3/corrupt/dmg" % (SURV, B),
        "execute if score @s rpg_lub_t matches 40 at @e[type=minecraft:marker,tag=rpg.lub.corrupt_c,limit=1] as @a[distance=..5,%s] run function %s/p3/corrupt/dmg" % (SURV, B),
        "execute if score @s rpg_lub_t matches 60 at @e[type=minecraft:marker,tag=rpg.lub.corrupt_c,limit=1] as @a[distance=..7,%s] run function %s/p3/corrupt/dmg" % (SURV, B),
        "execute if score @s rpg_lub_t matches 80 at @e[type=minecraft:marker,tag=rpg.lub.corrupt_c,limit=1] as @a[distance=..9,%s] run function %s/p3/corrupt/dmg" % (SURV, B),
        "execute if score @s rpg_lub_t matches 100 at @e[type=minecraft:marker,tag=rpg.lub.corrupt_c,limit=1] as @a[distance=..11,%s] run function %s/p3/corrupt/dmg" % (SURV, B),
        "execute if score @s rpg_lub_t matches 120 at @e[type=minecraft:marker,tag=rpg.lub.corrupt_c,limit=1] as @a[distance=..12,%s] run function %s/p3/corrupt/dmg" % (SURV, B),
        "execute if score @s rpg_lub_t matches 130.. run function %s/p3/corrupt/end" % B,
    ])
    wr.w("p3/corrupt/dmg", [boss_dmg_player(2, "minecraft:magic")])
    wr.w("p3/corrupt/end", [
        "function %s/fx/corrupt/end" % LUF,
        "kill @e[type=minecraft:marker,tag=rpg.lub.corrupt_c]",
        "function %s/p3/free" % B,
    ])

    # ---- 5) 七罪合奏（sk=35，大招）+ 米迦勒 3（第 3 次合奏打断第二段 + 60 伤）+ 4 秒消化破绽（x2 易伤 + U11）
    duet_start = [
        "execute if score #ult %s matches 1 run tag @s add rpg.lub.u1" % O,
        "execute if score #ult %s matches 2 run tag @s add rpg.lub.u2" % O,
        "execute if score #ult %s matches 3 run tag @s add rpg.lub.u3" % O,
        "scoreboard players set @s rpg_lub_c 0",
        "scoreboard players set @s rpg_lub_st 1",
        "scoreboard players set @s rpg_lub_sk 35",
        "scoreboard players set @s rpg_lub_t 0",
        "scoreboard players set #m3_cancel %s 0" % O,
        "scoreboard players add #duet_n %s 1" % O,
        "scoreboard players add #duet_rot %s 1" % O,
        "execute if score #duet_rot %s matches 4.. run scoreboard players set #duet_rot %s 1" % (O, O),
        "data merge entity @s {NoAI:1b}",
        "function %s/vo/l14" % B,
    ]
    for idx, a, b, _zh in DUET_PAIRS:
        duet_start += [
            "execute if score #duet_rot %s matches %d run scoreboard players set #duet_a %s %d" % (O, idx, O, a),
            "execute if score #duet_rot %s matches %d run scoreboard players set #duet_b %s %d" % (O, idx, O, b),
            "execute if score #duet_rot %s matches %d run function %s/pillars/duet {a:%d,b:%d}" % (O, idx, LUF, a, b),
        ]
    # 第 3 次合奏（或血线 250）：标记本轮合奏触发米迦勒虚影 3（全场仅一次）
    duet_start += [
        "scoreboard players set #duet_m3 %s 0" % O,
        "execute if score #m3_done %s matches 0 if score #duet_n %s matches 3 run scoreboard players set #duet_m3 %s 1" % (O, O, O),
        "execute if score #m3_done %s matches 0 if score #ult %s matches 3 run scoreboard players set #duet_m3 %s 1" % (O, O, O),
    ]
    wr.w("p3/duet/start", duet_start)

    wr.w("p3/duet/tick", [
        "# 0.8s 后释放第一柱罪约",
        "execute if score @s rpg_lub_t matches 16 run function %s/p3/duet/cast_a" % B,
        "# 第三次合奏：第二段将要叠上时唤出米迦勒虚影 3",
        "execute if score @s rpg_lub_t matches 44 if score #duet_m3 %s matches 1 run function %s/p3/duet/call_m3" % (O, B),
        "# 3s（60 刻）后叠上第二柱罪约（若已被米迦勒 3 打断则跳过）",
        "execute if score @s rpg_lub_t matches 76 if score #m3_cancel %s matches 0 run function %s/p3/duet/cast_b" % (O, B),
        "execute if score @s rpg_lub_t matches 76 if score #m3_cancel %s matches 1 run scoreboard players set #m3_cancel %s 0" % (O, O),
        "# 合奏结束 → 进入 4 秒消化破绽（x2 伤害）",
        "execute if score @s rpg_lub_t matches 90.. run function %s/p3/digest/start" % B,
    ])
    wr.w("p3/duet/cast_a", [
        "scoreboard players set #borrow_pct %s 100" % O,
        "scoreboard players set #keep_pos %s 0" % O,
        "scoreboard players operation #pick_lord %s = #duet_a %s" % (O, O),
        "function %s/borrow/dispatch_ult" % B,
        "scoreboard players set #borrow_pct %s 0" % O,
    ])
    wr.w("p3/duet/cast_b", [
        "scoreboard players set #borrow_pct %s 100" % O,
        "scoreboard players set #keep_pos %s 0" % O,
        "scoreboard players operation #pick_lord %s = #duet_b %s" % (O, O),
        "function %s/borrow/dispatch_ult" % B,
        "scoreboard players set #borrow_pct %s 0" % O,
    ])
    wr.w("p3/duet/call_m3", [
        "scoreboard players set #duet_m3 %s 0" % O,
        "execute if score #m3_done %s matches 1 run return 0" % O,
        "scoreboard players set #m3_done %s 1" % O,
        "function %s/michael/appear {n:3}" % LUF,
    ])

    # ---- 消化破绽（st=2，4 秒 = 80 刻，受到伤害 x2）
    wr.w("p3/digest/start", [
        "scoreboard players set @s rpg_lub_st 2",
        "scoreboard players set @s rpg_lub_sk 0",
        "scoreboard players set @s rpg_lub_t 80",
        "tag @s add rpg.lub.digest",
        "data merge entity @s {NoAI:1b}",
        _anim("stagger"),
        "function %s/fx/digest/on" % LUF,
        "execute as @e[%s,distance=..%d] run function %s/say/u11" % (REAL_P, BAR_RANGE, LUF),
    ])
    wr.w("p3/digest/tick", [
        "scoreboard players remove @s rpg_lub_t 1",
        "execute if score @s rpg_lub_t matches ..0 run function %s/p3/digest/end" % B,
    ])
    wr.w("p3/digest/end", [
        "tag @s remove rpg.lub.digest",
        "function %s/fx/digest/off" % LUF,
        "function %s/p3/free" % B,
    ])

    # ---- 6) 真实与虚妄（sk=36）：1 真身（有影子）+ 2 虚妄分身（无影子，击中炸开反伤 6）
    wr.w("p3/truth/start", [
        "scoreboard players set @s rpg_lub_st 1",
        "scoreboard players set @s rpg_lub_sk 36",
        "scoreboard players set @s rpg_lub_t 0",
        "function %s/p3/truth/clear_clones" % B,
        "function %s/fx/blink/out" % LUF,
        _anim("burrow"),
        "data merge entity @s {NoAI:1b,Invulnerable:1b}",
        "execute unless score #vo_l15 %s matches 1 as @e[%s,distance=..%d] run function %s/say/u10" % (O, REAL_P, BAR_RANGE, LUF),
        "function %s/vo/l15" % B,
    ])
    wr.w("p3/truth/tick", [
        "execute if score @s rpg_lub_t matches 20 run function %s/p3/truth/emerge3" % B,
        "execute if score @s rpg_lub_t matches 32.. run function %s/p3/free" % B,
    ])
    wr.w("p3/truth/emerge3", [
        "data merge entity @s {Invulnerable:0b}",
        "execute store result score #tr_real %s run random value 1..3" % O,
        "execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~14 ~ ~ run function %s/p3/truth/slot1" % B,
        "execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~-7 ~ ~12 run function %s/p3/truth/slot2" % B,
        "execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] positioned ~-7 ~ ~-12 run function %s/p3/truth/slot3" % B,
        "scoreboard players set #truth_t %s 240" % O,
        "tp @e[tag=rpg.lub.rig,limit=1] @s",
        _anim("emerge"),
        "function %s/fx/shadow_on" % LUF,
    ])
    for slot in (1, 2, 3):
        wr.w("p3/truth/slot%d" % slot, [
            "execute if score #tr_real %s matches %d run return run function %s/p3/truth/place_real" % (O, slot, B),
            "function %s/p3/truth/place_clone" % B,
        ])
    wr.w("p3/truth/place_real", [
        "tp @s ~ ~ ~",
        "execute as @s at @s run function %s/p3/truth/fx_in" % B,
    ])
    wr.w("p3/truth/fx_in", store_pos_xz() + [
        "function %s/fx/blink/in with storage rpg:lub_m m" % LUF,
    ])
    wr.w("p3/truth/place_clone", [
        "scoreboard players add #cid %s 1" % O,
        "summon minecraft:vindicator ~ ~ ~ {NoAI:1b,Silent:1b,PersistenceRequired:1b,Health:100f,"
        "Tags:[\"rpg.lub.clone_hit\",\"rpg.lub.mob\",\"rpg.lub.cl_new\"],"
        "attributes:[{id:\"minecraft:max_health\",base:100f},{id:\"minecraft:scale\",base:2.4f}],"
        "active_effects:[{id:\"minecraft:invisibility\",duration:-1,amplifier:0,show_particles:0b}]}",
        "scoreboard players operation @e[tag=rpg.lub.cl_new] rpg_lub_id = #cid %s" % O,
        "execute as @e[tag=rpg.lub.cl_new,limit=1] at @s run function %s/p3/truth/clone_rig" % B,
        "execute as @e[tag=rpg.lub.cl_new,limit=1] at @s run function %s/p3/truth/fx_in" % B,
        "tag @e[tag=rpg.lub.cl_new] remove rpg.lub.cl_new",
    ])
    wr.w("p3/truth/clone_rig", spawn_rig_lines("rpg:satan_heart/summon_clone", "rpg.lub.c_rig", invuln=True, id_from_self=True))

    # 玩家打中虚妄分身的进度触发（即时反伤 6 + 炸开）
    wr.wj("data/rpg/advancement/lucifer_boss/hit_clone.json", {
        "criteria": {
            "hit": {
                "trigger": "minecraft:player_hurt_entity",
                "conditions": {
                    "entity": [{
                        "condition": "minecraft:entity_properties",
                        "entity": "this",
                        "predicate": {"nbt": "{Tags:[\"rpg.lub.clone_hit\"]}"},
                    }]
                },
            }
        },
        "rewards": {"function": "%s/p3/truth/on_player_hit" % B},
    })
    wr.w("p3/truth/on_player_hit", [
        "advancement revoke @s only rpg:lucifer_boss/hit_clone",
        "# 反伤 6 并炸开最近被打中的虚妄分身",
        boss_dmg_player(6, "minecraft:magic"),
        "execute as @e[tag=rpg.lub.clone_hit,distance=..16,limit=1,sort=nearest] at @s run function %s/p3/truth/pop_one" % B,
    ])
    wr.w("p3/truth/check_clone", [
        "# 兜底检测非玩家/范围伤害命中分身",
        "execute store result score #ht %s run data get entity @s HurtTime 1" % O,
        "execute if score #ht %s matches ..0 run return 0" % O,
        "execute as @a[distance=..8,%s,limit=1,sort=nearest] run function %s/p3/truth/recoil_dmg" % (SURV, B),
        "function %s/p3/truth/pop_one" % B,
    ])
    wr.w("p3/truth/recoil_dmg", [boss_dmg_player(6, "minecraft:magic")])
    wr.w("p3/truth/pop_one", store_pos_xz() + [
        "function %s/fx/truth/pop with storage rpg:lub_m m" % LUF,
        "scoreboard players operation #cid %s = @s rpg_lub_id" % O,
        "execute as @e[tag=rpg.lub.c_rig] if score @s rpg_lub_id = #cid %s run function %s/clear_unit" % (O, B),
        "tp @s ~ -256 ~",
        "kill @s",
    ])
    wr.w("p3/truth/clear_clones", [
        "execute as @e[tag=rpg.lub.c_rig] run function %s/clear_unit" % B,
        "execute as @e[tag=rpg.lub.clone_hit] run function %s/clear_unit" % B,
        "scoreboard players set #truth_t %s 0" % O,
        "execute as @e[%s,limit=1] at @s run function %s/fx/shadow_off" % (UNIT, LUF),
    ])

    # ---- 7) 金苹果的诱惑（每 60s 场边落 1 枚；捡起 15s +40% 伤且魔化 +10[+10 契约]；20s 无人捡化为虚空斑）
    apple_spots = [(20, 0), (-20, 0), (0, 20), (0, -20), (15, 15), (-15, -15)]
    drop_ap = [
        "scoreboard players set #apple_t %s 1200" % O,
        "execute store result score #as %s run random value 1..%d" % (O, len(apple_spots)),
    ]
    for i, (ax, az) in enumerate(apple_spots, 1):
        drop_ap.append("execute if score #as %s matches %d positioned ~%d ~ ~%d run function %s/p3/apple/spawn_at" % (O, i, ax, az, B))
    wr.w("p3/apple/drop", drop_ap)
    wr.w("p3/apple/spawn_at", [
        "summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.apple\",\"rpg.lub.ap_new\"]}",
        "summon minecraft:item ~ ~0.4 ~ {PickupDelay:32767s,Age:-32768s,Invulnerable:1b,NoGravity:1b,"
        "Tags:[\"rpg.lub.apple_it\"],Item:{id:\"minecraft:golden_apple\",count:1}}",
        "scoreboard players set @e[tag=rpg.lub.ap_new] rpg_lub_t 400",
        "execute as @e[tag=rpg.lub.ap_new,limit=1] at @s run function %s/p3/apple/fx_land" % B,
        "tag @e[tag=rpg.lub.ap_new] remove rpg.lub.ap_new",
        "execute as @e[%s,distance=..%d] run function %s/say/u09" % (REAL_P, BAR_RANGE, LUF),
        "function %s/vo/l16" % B,
    ])
    wr.w("p3/apple/fx_land", store_pos_xz() + [
        "function %s/apple/land with storage rpg:lub_m m" % LUF,
    ])
    wr.w("p3/apple/tick_one", [
        "execute if entity @e[%s,distance=..2.2] run return run function %s/p3/apple/pickup" % (REAL_P, B),
        "scoreboard players remove @s rpg_lub_t 1",
        "execute if score @s rpg_lub_t matches ..0 run function %s/p3/apple/rot" % B,
    ])
    wr.w("p3/apple/pickup", [
        "execute as @e[%s,distance=..2.2,limit=1,sort=nearest] at @s run function %s/p3/apple/grant" % (REAL_P, B),
        "kill @e[type=minecraft:item,tag=rpg.lub.apple_it,distance=..3]",
        "kill @s",
    ])
    wr.w("p3/apple/grant", [
        "function %s/apple/pickup" % LUF,
        "# 15 秒伤害 +40%，魔化 +10（签了七罪契约再 +10）",
        "scoreboard players set @s rpg_lub_ap 300",
        "scoreboard players add @s rpg_taint 10",
        "execute if score @s rpg_pact matches 1..7 run scoreboard players add @s rpg_taint 10",
        "execute if score @s rpg_taint matches 101.. run scoreboard players set @s rpg_taint 100",
    ])
    wr.w("p3/apple/rot", store_pos_xz() + [
        "function %s/apple/rot with storage rpg:lub_m m" % LUF,
        "kill @e[type=minecraft:item,tag=rpg.lub.apple_it,distance=..3]",
        "function %s/puddle/spawn_here" % B,
        "kill @s",
    ])

    # ---- 通用虚空斑（三阶段金苹果腐坏 & 四阶段虚空蛞蝓共用，踩中 3s 虚空触印 +25% 易伤）
    wr.w("puddle/spawn_here", [
        "execute store result score #np %s if entity @e[type=minecraft:marker,tag=rpg.lub.puddle]" % O,
        "execute if score #np %s matches %d.. run return 0" % (O, CAP_PUDDLE),
        "scoreboard players add #pid %s 1" % O,
        "summon minecraft:marker ~ ~ ~ {Tags:[\"rpg.lub.puddle\",\"rpg.lub.pd_new\"]}",
        "scoreboard players operation @e[tag=rpg.lub.pd_new] rpg_lub_id = #pid %s" % O,
        "scoreboard players set @e[tag=rpg.lub.pd_new] rpg_lub_t 300",
        "execute as @e[tag=rpg.lub.pd_new,limit=1] at @s run function %s/puddle/fx_spawn" % B,
        "tag @e[tag=rpg.lub.pd_new] remove rpg.lub.pd_new",
    ])
    wr.w("puddle/fx_spawn", store_pos_xz() + [
        "execute store result storage rpg:lub_m m.id int 1 run scoreboard players get @s rpg_lub_id",
        "function %s/fx/puddle/spawn with storage rpg:lub_m m" % LUF,
    ])
    wr.w("puddle/tick_one", [
        "scoreboard players remove @s rpg_lub_t 1",
    ] + every_n(5, "@s rpg_lub_t") + [
        "execute if score #m %s matches 0 as @e[%s,distance=..2.5,tag=!rpg.lub.sanct] run scoreboard players set @s rpg_lub_vm 60" % (O, REAL_P),
        "execute if score @s rpg_lub_t matches ..0 run function %s/puddle/clear_one" % B,
    ])
    wr.w("puddle/clear_one", [
        "execute store result storage rpg:lub_m m.id int 1 run scoreboard players get @s rpg_lub_id",
        "function %s/fx/puddle/clear with storage rpg:lub_m m" % LUF,
        "kill @s",
    ])

    # ---- 三阶段子实体总每刻调度（at 战场中心）
    wr.w("p3/tick_sub", [
        "execute if entity @e[type=minecraft:marker,tag=rpg.lub.trail,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.trail] at @s run function %s/p3/trail/tick_one" % B,
        "execute if entity @e[type=minecraft:marker,tag=rpg.lub.rift_mk,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.rift_mk] at @s run function %s/p3/rift/tick_mk" % B,
        "execute if entity @e[tag=rpg.lub.clone_hit,limit=1] as @e[tag=rpg.lub.clone_hit] at @s run function %s/p3/truth/check_clone" % B,
        "execute if score #truth_t %s matches 1.. run scoreboard players remove #truth_t %s 1" % (O, O),
        "execute if score #truth_t %s matches 1.. unless entity @e[tag=rpg.lub.clone_hit] run function %s/p3/truth/clear_clones" % (O, B),
        "execute if score #truth_t %s matches 0 if entity @e[tag=rpg.lub.clone_hit] run function %s/p3/truth/clear_clones" % (O, B),
        "scoreboard players remove #apple_t %s 1" % O,
        "execute if score #apple_t %s matches ..0 run function %s/p3/apple/drop" % (O, B),
        "execute if entity @e[type=minecraft:marker,tag=rpg.lub.apple,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.apple] at @s run function %s/p3/apple/tick_one" % B,
        "execute if entity @e[type=minecraft:marker,tag=rpg.lub.puddle,limit=1] as @e[type=minecraft:marker,tag=rpg.lub.puddle] at @s run function %s/puddle/tick_one" % B,
    ])
