execute facing entity @e[tag=rpg.unit.f,distance=..12,limit=1,sort=nearest] feet run tp @s ^ ^ ^2.2 ~ 0
execute store result storage rpg:lub_m m.x int 1 run data get entity @s Pos[0] 1
execute store result storage rpg:lub_m m.z int 1 run data get entity @s Pos[2] 1
function rpg:lufinal/fx/pounce/hit with storage rpg:lub_m m
execute as @e[tag=rpg.unit.f,distance=..3.4] run function rpg:lucifer_boss/p3/pounce/dmg
