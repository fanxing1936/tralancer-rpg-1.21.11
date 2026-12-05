tag @s add rpg.lub.refr
execute store result entity @s Rotation[0] float 1 run random value -180..179
scoreboard players add @s rpg_lub_t 18
execute store result storage rpg:lub_m m.x int 1 run data get entity @s Pos[0] 1
execute store result storage rpg:lub_m m.y int 1 run data get entity @s Pos[1] 1
execute store result storage rpg:lub_m m.z int 1 run data get entity @s Pos[2] 1
function rpg:lufinal/fx/pinwheel/refract with storage rpg:lub_m m
