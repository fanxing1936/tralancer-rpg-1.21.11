data modify entity @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] teleport_duration set value 0
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] ~-102.363 ~120.000 ~-71.741 -54.98 43.83
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:ambient.basalt_deltas.mood master @s ~ ~ ~ 1.5 0.6
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:item.elytra.flying master @s ~ ~ ~ 0.4 0.5
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run particle minecraft:white_ash ~ ~60 ~ 40 30 40 0 400 force @a[tag=rpg.luf.cut]
function rpg:lufinal/vo/reset
function rpg:lufinal/clear_all
kill @e[tag=rpg.luf.spine]
scoreboard players set #bgm_keep rpg_lufinal 0
