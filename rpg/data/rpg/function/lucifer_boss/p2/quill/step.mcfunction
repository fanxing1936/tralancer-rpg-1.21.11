scoreboard players remove @s rpg_lub_t 1
execute if score @s rpg_lub_t matches ..0 run return run kill @s
tp @s ^ ^ ^1.1
execute unless block ~ ~ ~ #minecraft:replaceable run return run kill @s
execute positioned ~ ~-0.6 ~ if entity @e[tag=rpg.unit.f,distance=..1.4] run return run function rpg:lucifer_boss/p2/quill/hit
