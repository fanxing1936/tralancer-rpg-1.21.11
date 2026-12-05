data modify entity @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] teleport_duration set value 0
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] ~17.366 ~8.000 ~17.983 136.00 11.31
function rpg:lufinal/music/stop
execute as @e[tag=rpg.luf.esc,type=minecraft:vindicator] run function rpg:eschaton/anim/death
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:entity.wither.death master @s ~ ~ ~ 1 0.5
