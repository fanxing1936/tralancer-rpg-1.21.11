scoreboard players remove @s rpg_lub_cd 1
execute if score @s rpg_lub_cd matches 1.. run return 0
scoreboard players set @s rpg_lub_cd 80
execute if entity @e[tag=rpg.unit.f,distance=..20] run function rpg:lucifer_boss/p2/whisperer/blink
