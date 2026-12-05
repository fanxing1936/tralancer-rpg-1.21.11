execute if score @s rpg_lub_t matches 1.. run return run function rpg:lucifer_boss/p2/leaper/air
scoreboard players remove @s rpg_lub_cd 1
execute if score @s rpg_lub_cd matches 1.. run return 0
scoreboard players set @s rpg_lub_cd 90
execute if entity @e[tag=rpg.unit.f,distance=..16] run function rpg:lucifer_boss/p2/leaper/jump
