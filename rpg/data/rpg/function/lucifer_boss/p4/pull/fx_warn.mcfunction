execute store result storage rpg:lub_m m.x int 1 run data get entity @s Pos[0] 1
execute store result storage rpg:lub_m m.z int 1 run data get entity @s Pos[2] 1
data modify storage rpg:lub_m m.r set value 4
execute store result storage rpg:lub_m m.t int 1 run scoreboard players get @s rpg_lub_t
function rpg:lufinal/fx/warn_circle with storage rpg:lub_m m
