data modify entity @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] teleport_duration set value 3
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run particle minecraft:dust{color:[0.75,0.95,0.45],scale:2.4} ~0.00 ~34.00 ~-1.00 0.4 0.4 0.4 0 10 force @a[tag=rpg.luf.cut]
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run particle minecraft:dust{color:[1.0,0.85,0.35],scale:2.0} ~0.00 ~35.00 ~-0.90 0.4 0.4 0.4 0 6 force @a[tag=rpg.luf.cut]
