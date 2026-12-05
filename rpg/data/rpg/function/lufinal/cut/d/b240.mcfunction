data modify entity @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] teleport_duration set value 0
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] ~-4.104 ~60.000 ~11.276 -160.00 78.69
execute as @e[tag=rpg.luf.mic,type=minecraft:vindicator] run function rpg:michael_spirit/anim/enter/throw_down
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/cut/fx/spine_fall
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/cut/fx/omen
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:item.trident.riptide_3 master @s ~ ~ ~ 2 0.5
