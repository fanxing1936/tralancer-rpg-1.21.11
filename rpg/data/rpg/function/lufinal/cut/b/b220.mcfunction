execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/cut/fx/bolt_pillar/3
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/pillars/on/3
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:ambient.cave master @s ~ ~ ~ 1 0.5
effect give @a[tag=rpg.luf.cut] minecraft:darkness 3 0 true
