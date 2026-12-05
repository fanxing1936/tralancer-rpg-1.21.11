# 锚点：有战场中心就用它；过场 A（BOSS 还没生成）用无底坑中心或调用者脚下
kill @e[type=minecraft:marker,tag=rpg.luf.anchor]
execute if entity @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run return run summon minecraft:marker ~ ~ ~ {Tags:["rpg.luf.anchor"]}
execute if score #abyss_spawn rpg_lub matches 1 run return run function rpg:lufinal/cut/anchor_abyss with storage rpg:abyss center
summon minecraft:marker ~ ~ ~ {Tags:["rpg.luf.anchor"]}
