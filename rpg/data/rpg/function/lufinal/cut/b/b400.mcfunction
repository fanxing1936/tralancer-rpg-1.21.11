execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/cut/fx/drain/2
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:entity.ravager.roar master @s ~ ~ ~ 1.5 0.5
