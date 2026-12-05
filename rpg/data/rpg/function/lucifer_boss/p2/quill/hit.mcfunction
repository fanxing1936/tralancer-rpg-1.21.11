execute store result storage rpg:lub_m m.x int 1 run data get entity @s Pos[0] 1
execute store result storage rpg:lub_m m.y int 1 run data get entity @s Pos[1] 1
execute store result storage rpg:lub_m m.z int 1 run data get entity @s Pos[2] 1
function rpg:lufinal/fx/quill/hit with storage rpg:lub_m m
execute positioned ~ ~-0.6 ~ as @e[tag=rpg.unit.f,distance=..1.4,limit=1,sort=nearest] run function rpg:lucifer_boss/p2/quill/dmg
kill @s
