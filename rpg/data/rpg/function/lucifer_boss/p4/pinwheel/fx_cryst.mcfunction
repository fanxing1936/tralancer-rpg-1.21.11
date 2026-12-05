execute store result storage rpg:lub_m m.x int 1 run data get entity @s Pos[0] 1
execute store result storage rpg:lub_m m.z int 1 run data get entity @s Pos[2] 1
execute store result storage rpg:lub_m m.id int 1 run scoreboard players get @s rpg_lub_id
function rpg:lufinal/fx/pinwheel/crystal with storage rpg:lub_m m
