data modify entity @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] teleport_duration set value 0
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] ~0.000 ~2.000 ~26.000 -180.00 -4.40
stopsound @a[tag=rpg.luf.cut] record
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:block.beacon.activate master @s ~ ~ ~ 2 0.5
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/cut/fx/beam_up {c:6280844}
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/cut/fx/root_ring
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run particle minecraft:dust{color:[0.37,0.84,0.55],scale:1.8} ~ ~2 ~ 8 1 8 0 80 force @a[tag=rpg.luf.cut]
