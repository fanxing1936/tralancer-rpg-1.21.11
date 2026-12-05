scoreboard players remove @s rpg_lub_t 1
execute if score @s rpg_lub_t matches ..0 run return run kill @s
tp @s ^ ^ ^0.9
execute unless block ~ ~ ~ #minecraft:replaceable run return run kill @s
# 命中水晶折射（每颗弹折射一次）
execute unless entity @s[tag=rpg.lub.refr] if entity @e[type=minecraft:marker,tag=rpg.lub.crystal,distance=..1.8] run function rpg:lucifer_boss/p4/pinwheel/refract
# 命中玩家（7 伤）
execute positioned ~ ~-0.8 ~ if entity @e[tag=rpg.unit.f,distance=..1.2] run return run function rpg:lucifer_boss/p4/pinwheel/bolt_hit
