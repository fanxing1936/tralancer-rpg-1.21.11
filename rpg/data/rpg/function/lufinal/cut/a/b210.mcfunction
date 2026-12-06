data modify entity @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] teleport_duration set value 0
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] ~0.000 ~2.500 ~6.000 -180.00 0.95
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/cut/fx/root_ring
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:entity.generic.explode master @s ~ ~ ~ 0.8 0.6
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.lucifer1
execute as @a[tag=rpg.luf.cut] at @s run playsound rpg:bgm.lucifer1 record @s ~ ~ ~ 1 1
scoreboard players set #bgm_keep rpg_lufinal 1
