data modify entity @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] teleport_duration set value 0
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] ~-2.394 ~16.000 ~6.578 -160.00 -15.95
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/cut/fx/beam_tint_all {c:11111423}
function rpg:lufinal/sub/l12
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run execute as @e[tag=rpg.luf.dragon] run data merge entity @s {start_interpolation:0,interpolation_duration:40,transformation:{scale:[0.01f,0.01f,0.01f]}}
