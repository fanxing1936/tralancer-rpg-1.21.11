scoreboard players remove @s rpg_lub_t 1
execute if score @s rpg_lub_t matches 1.. run return 0
execute store result storage rpg:lub_m m.x int 1 run data get entity @s Pos[0] 1
execute store result storage rpg:lub_m m.z int 1 run data get entity @s Pos[2] 1
function rpg:lufinal/fx/pull/boom with storage rpg:lub_m m
execute as @e[tag=rpg.unit.f,distance=..4] run function rpg:lucifer_boss/p4/pull/boom_dmg
kill @s
