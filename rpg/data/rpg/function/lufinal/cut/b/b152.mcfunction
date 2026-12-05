execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run execute as @e[tag=rpg.luf.capple] run data modify entity @s text.text set value ""
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run execute as @e[tag=rpg.luf.dragon] run data modify entity @s text.color set value "#B8322A"
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:entity.warden.heartbeat master @s ~ ~ ~ 2 0.4
