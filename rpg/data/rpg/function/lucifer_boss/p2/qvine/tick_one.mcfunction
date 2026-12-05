scoreboard players remove @s rpg_lub_t 1
execute if score @s rpg_lub_t matches ..0 run return run function rpg:lucifer_boss/p2/qvine/die
scoreboard players remove @s rpg_lub_cd 1
execute if score @s rpg_lub_cd matches 1.. run return 0
scoreboard players set @s rpg_lub_cd 40
execute if entity @e[tag=rpg.unit.f,distance=..24] run function rpg:lucifer_boss/p2/qvine/shoot
