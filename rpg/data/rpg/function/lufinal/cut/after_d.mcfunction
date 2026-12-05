# 场 D 之后：三位一体的光在每个参战者身上亮 6 秒；路西法虚影离场
execute as @a[tag=rpg.luf.cut] at @s run particle minecraft:end_rod ~ ~1 ~ 0.4 1 0.4 0.02 40 force
effect give @a[tag=rpg.luf.cut] minecraft:glowing 6 0 true
execute as @e[tag=rpg.luf.phantom] run function rpg:lufinal/cut/kill_actor
kill @e[tag=rpg.luf.tol]
