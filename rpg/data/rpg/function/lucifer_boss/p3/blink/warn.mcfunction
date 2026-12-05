execute store result storage rpg:lub_m m.x int 1 run data get entity @s Pos[0] 1
execute store result storage rpg:lub_m m.z int 1 run data get entity @s Pos[2] 1
data modify storage rpg:lub_m m.r set value 3
data modify storage rpg:lub_m m.t set value 20
function rpg:lufinal/fx/warn_circle with storage rpg:lub_m m
function rpg:lufinal/fx/pounce/warn with storage rpg:lub_m m
