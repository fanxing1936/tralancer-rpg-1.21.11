data modify entity @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] teleport_duration set value 0
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] ~31.820 ~12.000 ~31.820 135.00 11.31
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/cut/fx/spine_hit
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:entity.generic.explode master @s ~ ~ ~ 2 0.4
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:item.trident.thunder master @s ~ ~ ~ 2 0.6
execute as @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] at @s run tp @s ~0.35 ~-0.25 ~ ~ ~
