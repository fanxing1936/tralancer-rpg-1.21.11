scoreboard players remove @s rpg_lub_t 1
execute if score @s rpg_lub_t matches 1.. run return 0
execute store result storage rpg:lub_m m.x int 1 run data get entity @s Pos[0] 1
execute store result storage rpg:lub_m m.z int 1 run data get entity @s Pos[2] 1
function rpg:lufinal/fx/seed/burst with storage rpg:lub_m m
tag @s remove rpg.lub.seed
tag @s add rpg.lub.cloud
scoreboard players set @s rpg_lub_t 100
