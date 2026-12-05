# -*- coding: utf-8 -*-
"""路西法终战专属传说武器「始与终」（The Beginning and The End）、自定义伤害类型与首杀播报人名提取。

「始与终」属性提案（待定问题 8 默认值，供用户审定）：
  - 基底：下界合金剑（暂不写未到位的资源包 item_model，保留 custom_model_data 1110050 供后续接贴图）
  - 品级：[传说]（首杀专属掉落，原质 10 阶毕业级双刃手感）
  - 基础属性：攻击伤害 +11（合计 12）、攻击速度 2.0（-2.0 修正，贴合原作双刃快攻）、攻击距离 +0.5
  - 附魔：锋利 V、耐久 V、横扫之刃 III、抢夺 III
  - 双生被动（零常驻 tick 开销，仅在持此武器命中/击杀时通过进度触发）：
      1. 虚空印记（始 · Void Strike）：命中敌人种下虚空裂印（持续 4 秒）；再次命中带印敌人时
         触发虚空爆发（+6 绕过无敌帧魔法伤害，冷却 2 秒，以 gametime 计时），对首领触发时同时回复 2 点生命。
      2. 终焉汲取（终 · Leeching）：击杀带有虚空裂印的敌人时，回复 4 点生命（2 颗心）。
"""

import rpg_ui_style as ui
from lucifer_final_lib import B, BAR_RANGE, LUF, O, REAL_ANY

BEGIN_END_CMD = 1110050
LEGEND_COL = ui.tier_colour("legend")


def _seg(text, col=None, bold=False, italic=False):
    out = {"text": text, "italic": italic}
    if col:
        out["color"] = col
    if bold:
        out["bold"] = True
    return out


def build(wr):
    # ---- 1. 自定义伤害类型：四阶段冲锋每刻持续伤害 & 始与终虚空爆发伤害（均绕过无敌帧）
    wr.wj("data/rpg/damage_type/lufinal_charge.json", {
        "message_id": "magic",
        "scaling": "when_caused_by_living_non_player",
        "exhaustion": 0.0,
    })
    wr.hook_mc_tag("damage_type", "bypasses_cooldown", "rpg:lufinal_charge")
    wr.hook_mc_tag("damage_type", "no_knockback", "rpg:lufinal_charge")

    wr.wj("data/rpg/damage_type/begin_end_void.json", {
        "message_id": "magic",
        "scaling": "when_caused_by_living_non_player",
        "exhaustion": 0.0,
    })
    wr.hook_mc_tag("damage_type", "bypasses_cooldown", "rpg:begin_end_void")

    # ---- 2. 首杀参战玩家姓名提取（供 rpg:lufinal/say/u15 {players} 使用）
    wr.wj("data/rpg/loot_table/lufinal/player_name.json", {
        "type": "minecraft:generic",
        "pools": [{
            "rolls": 1,
            "entries": [{
                "type": "minecraft:item",
                "name": "minecraft:player_head",
                "functions": [{"function": "minecraft:fill_player_head", "entity": "this"}],
            }],
        }],
    })
    wr.w("fk/broadcast", [
        "# 汇总所有参战玩家名字串写入 storage rpg:lufinal fk.players，并调用 rpg:lufinal/say/u15。",
        "data modify storage rpg:lufinal fk set value {players:\"\",cur:\"\"}",
        "scoreboard players set #fk_cnt %s 0" % O,
        "execute as @e[%s,tag=rpg.lub.part] run function %s/fk/add_one" % (REAL_ANY, B),
        "execute if score #fk_cnt %s matches 0 as @e[%s,distance=..%d] run function %s/fk/add_one" % (O, REAL_ANY, BAR_RANGE, B),
        "execute if score #fk_cnt %s matches 0 run data modify storage rpg:lufinal fk.players set value \"行者\"" % O,
        "function %s/say/u15 with storage rpg:lufinal fk" % LUF,
    ])
    wr.w("fk/add_one", [
        "kill @e[type=minecraft:item_display,tag=rpg.lub.nprobe]",
        "execute at @s run summon minecraft:item_display ~ ~ ~ {Tags:[\"rpg.lub.nprobe\"]}",
        "loot replace entity @e[type=minecraft:item_display,tag=rpg.lub.nprobe,limit=1] contents loot rpg:lufinal/player_name",
        "data modify storage rpg:lufinal fk.cur set from entity @e[type=minecraft:item_display,tag=rpg.lub.nprobe,limit=1] item.components.\"minecraft:profile\".name",
        "kill @e[type=minecraft:item_display,tag=rpg.lub.nprobe]",
        "execute if score #fk_cnt %s matches 0 run function %s/fk/set_first with storage rpg:lufinal fk" % (O, B),
        "execute if score #fk_cnt %s matches 1.. run function %s/fk/append_next with storage rpg:lufinal fk" % (O, B),
        "scoreboard players add #fk_cnt %s 1" % O,
    ])
    wr.w("fk/set_first", [
        "$data modify storage rpg:lufinal fk.players set value \"$(cur)\"",
    ])
    wr.w("fk/append_next", [
        "$data modify storage rpg:lufinal fk.players set value \"$(players)、$(cur)\"",
    ])

    # ---- 3. 传说武器「始与终」（The Beginning and The End）掉落表与双生被动
    lore = [
        ["", _seg(ui.fraktur("The Beginning and The End"), ui.BROADCAST_GLOSS)],
        ["", _seg("终战首杀专属 · 艾斯卡顿陨落于哈米吉多顿所遗双刃。", ui.MUTED)],
        ["", _seg("+------------------+", ui.WHITE)],
        ["", _seg("◆ 被动 · ", LEGEND_COL, True), _seg("虚空印记（始）", ui.BROADCAST_NAME, True)],
        ["", _seg("  命中种下虚空裂印（4秒）；再击带印目标触发 +6 虚空爆发（冷却2秒）。", ui.BROADCAST_BODY)],
        ["", _seg("◆ 被动 · ", LEGEND_COL, True), _seg("终焉汲取（终）", ui.BROADCAST_NAME, True)],
        ["", _seg("  击杀带印目标回复 4 点生命；对首领触发虚空爆发回复 2 点生命。", ui.BROADCAST_BODY)],
    ]
    wr.wj("data/rpg/loot_table/lufinal/begin_end.json", {
        "type": "minecraft:generic",
        "pools": [{
            "rolls": 1,
            "entries": [{
                "type": "minecraft:item",
                "name": "minecraft:netherite_sword",
                "functions": [
                    {
                        "function": "minecraft:set_components",
                        "components": {
                            "minecraft:custom_name": ["", _seg("[传说] ", LEGEND_COL, True), _seg("始与终", ui.WHITE, True)],
                            "minecraft:lore": lore,
                            "minecraft:rarity": "epic",
                            "minecraft:enchantment_glint_override": True,
                            "minecraft:custom_model_data": {"floats": [BEGIN_END_CMD]},
                            "minecraft:enchantments": {
                                "minecraft:sharpness": 5,
                                "minecraft:unbreaking": 5,
                                "minecraft:sweeping_edge": 3,
                                "minecraft:looting": 3,
                            },
                            "minecraft:attribute_modifiers": [
                                {"id": "rpg:begin_end_dmg", "type": "minecraft:attack_damage",
                                 "amount": 11.0, "operation": "add_value", "slot": "mainhand"},
                                {"id": "rpg:begin_end_spd", "type": "minecraft:attack_speed",
                                 "amount": -2.0, "operation": "add_value", "slot": "mainhand"},
                                {"id": "rpg:begin_end_rng", "type": "minecraft:entity_interaction_range",
                                 "amount": 0.5, "operation": "add_value", "slot": "mainhand"},
                            ],
                        },
                    },
                    {
                        "function": "minecraft:set_custom_data",
                        "tag": "{rpg_item:\"begin_end\",rpg_lufinal_weapon:1b,rpg_tier:\"legend\"}",
                    },
                ],
            }],
        }],
    })

    # 进度触发（仅主手持有「始与终」时进入，零常驻 tick 负担；字段严格符合 check_adv.py 原版词典）
    src_ent = {
        "equipment": {
            "mainhand": {
                "items": "minecraft:netherite_sword",
                "predicates": {"minecraft:custom_data": "{rpg_item:\"begin_end\"}"},
            }
        }
    }
    wr.wj("data/rpg/advancement/lucifer_boss/begin_end_hit.json", {
        "criteria": {
            "hit": {
                "trigger": "minecraft:player_hurt_entity",
                "conditions": {"damage": {"source_entity": src_ent}},
            }
        },
        "rewards": {"function": "%s/weapon/on_hit" % B},
    })
    wr.wj("data/rpg/advancement/lucifer_boss/begin_end_kill.json", {
        "criteria": {
            "kill": {
                "trigger": "minecraft:player_killed_entity",
                "conditions": {"killing_blow": {"source_entity": src_ent}},
            }
        },
        "rewards": {"function": "%s/weapon/on_kill" % B},
    })

    wr.w("weapon/on_hit", [
        "advancement revoke @s only rpg:lucifer_boss/begin_end_hit",
        "execute unless items entity @s weapon.mainhand minecraft:netherite_sword[minecraft:custom_data~{rpg_item:\"begin_end\"}] run return 0",
        "execute store result score #now %s run time query gametime" % O,
        "tag @s add rpg.lub.be_att",
        "# 扫描近距刚受击的敌对/首领目标（HurtTime=9..10）；跳过友军与玩家",
        "execute at @s as @e[distance=..6.5,type=!minecraft:player,type=!minecraft:item,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:text_display,type=!minecraft:block_display,tag=!rpg.ally,nbt={HurtTime:10s},limit=1,sort=nearest] run function %s/weapon/strike" % B,
        "tag @s remove rpg.lub.be_att",
    ])
    wr.w("weapon/strike", [
        "# 判断目标身上是否已有未过期的虚空裂印（4 秒 = 80 刻）",
        "scoreboard players add @s rpg_lub_vm 0",
        "scoreboard players operation #age %s = #now %s" % (O, O),
        "scoreboard players operation #age %s -= @s rpg_lub_vm" % O,
        "execute if score @s rpg_lub_vm matches 1.. if score #age %s matches 1..80 run return run function %s/weapon/burst" % (O, B),
        "# 种下新的虚空裂印（记录当前 gametime）",
        "scoreboard players operation @s rpg_lub_vm = #now %s" % O,
        "tag @s add rpg.lub.be_mark",
    ])
    wr.w("weapon/burst", [
        "# 检查攻击者 2 秒（40 刻）触发冷却",
        "scoreboard players operation #cd %s = #now %s" % (O, O),
        "scoreboard players operation #cd %s -= @a[tag=rpg.lub.be_att,limit=1] rpg_lub_t" % O,
        "execute if score @a[tag=rpg.lub.be_att,limit=1] rpg_lub_t matches 1.. if score #cd %s matches ..39 run return 0" % O,
        "scoreboard players operation @a[tag=rpg.lub.be_att,limit=1] rpg_lub_t = #now %s" % O,
        "scoreboard players set @s rpg_lub_vm 0",
        "tag @s remove rpg.lub.be_mark",
        "damage @s 6 rpg:begin_end_void by @a[tag=rpg.lub.be_att,limit=1]",
        "# 对首领触发虚空爆发时回复攻击者 2 点生命（1 颗心）",
        "execute if entity @s[tag=rpg.lub] as @a[tag=rpg.lub.be_att,limit=1] run function %s/weapon/heal_2" % B,
        "execute if entity @s[tag=rpg.demon] unless entity @s[tag=rpg.lub] as @a[tag=rpg.lub.be_att,limit=1] run function %s/weapon/heal_2" % B,
    ])
    wr.w("weapon/on_kill", [
        "advancement revoke @s only rpg:lucifer_boss/begin_end_kill",
        "# 击杀敌人回复 4 点生命（2 颗心，终焉汲取）",
        "function %s/weapon/heal_4" % B,
    ])
    wr.w("weapon/heal_2", [
        "# 玩家 NBT 不可直接修改；使用整秒再生 III（1 秒回复约 2 点生命）",
        "effect give @s minecraft:regeneration 1 2 true",
    ])
    wr.w("weapon/heal_4", [
        "# 瞬间治疗 I 精准回复 4 点生命（2 颗心）",
        "effect give @s minecraft:instant_health 1 0 true",
    ])
