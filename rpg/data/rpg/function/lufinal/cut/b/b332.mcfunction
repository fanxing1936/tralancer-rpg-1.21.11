execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/cut/fx/big_ring {c:11111423}
function rpg:lufinal/sub/l13
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:entity.generic.explode master @s ~ ~ ~ 2 0.5
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:entity.wither.spawn master @s ~ ~ ~ 1 0.5
