execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/cut/fx/beam_down
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/cut/fx/beam_up {c:14708991}
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:block.beacon.activate master @s ~ ~ ~ 2 1.2
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:block.beacon.activate master @s ~ ~ ~ 2 0.5
