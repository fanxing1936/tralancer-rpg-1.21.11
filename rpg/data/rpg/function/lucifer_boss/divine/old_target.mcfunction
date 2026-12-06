# 新约技能打到路西法：固定 100 点魔法伤害（不绕过保命物）
execute if entity @e[tag=rpg.unit,tag=rpg.divine.cast,limit=1] run damage @s 100 minecraft:magic by @e[tag=rpg.unit,tag=rpg.divine.cast,limit=1,sort=nearest]
execute unless entity @e[tag=rpg.unit,tag=rpg.divine.cast,limit=1] run damage @s 100 minecraft:magic
particle minecraft:enchanted_hit ~ ~3 ~ 0.8 1.5 0.8 0.1 16 normal
