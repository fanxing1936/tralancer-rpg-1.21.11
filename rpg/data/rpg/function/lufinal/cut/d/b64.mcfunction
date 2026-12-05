execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/cut/fx/spine_form
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:block.beacon.activate master @s ~ ~ ~ 2 1.4
