execute if entity @e[type=minecraft:marker,tag=rpg.lub.btgt] run tp @s @e[type=minecraft:marker,tag=rpg.lub.btgt,limit=1]
kill @e[type=minecraft:marker,tag=rpg.lub.btgt]
data merge entity @s {Invulnerable:0b}
tp @e[tag=rpg.lub.rig,limit=1] ~ ~ ~ ~ 0
execute store result storage rpg:lub_m m.x int 1 run data get entity @s Pos[0] 1
execute store result storage rpg:lub_m m.z int 1 run data get entity @s Pos[2] 1
function rpg:lufinal/fx/blink/in with storage rpg:lub_m m
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:satan_heart/anim/emerge
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:satan_heart/anim/pounce
function rpg:lufinal/fx/pounce/hit with storage rpg:lub_m m
execute as @e[tag=rpg.unit.f,distance=..3.6] run function rpg:lucifer_boss/p3/pounce/dmg
