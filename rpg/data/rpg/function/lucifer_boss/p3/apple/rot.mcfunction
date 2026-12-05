execute store result storage rpg:lub_m m.x int 1 run data get entity @s Pos[0] 1
execute store result storage rpg:lub_m m.z int 1 run data get entity @s Pos[2] 1
function rpg:lufinal/apple/rot with storage rpg:lub_m m
kill @e[type=minecraft:item,tag=rpg.lub.apple_it,distance=..3]
function rpg:lucifer_boss/puddle/spawn_here
kill @s
