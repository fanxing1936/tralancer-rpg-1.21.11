execute store result storage rpg:lub_m m.x int 1 run data get entity @s Pos[0] 1
execute store result storage rpg:lub_m m.z int 1 run data get entity @s Pos[2] 1
data modify storage rpg:lub_m m.r set value 4
data modify storage rpg:lub_m m.t set value 40
execute as @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] at @s run function rpg:lufinal/fx/spew/orb with storage rpg:lub_m m
function rpg:lufinal/fx/warn_circle with storage rpg:lub_m m
