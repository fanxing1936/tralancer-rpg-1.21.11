execute unless dimension minecraft:overworld run return 0
execute unless entity @e[type=minecraft:villager,tag=rpg.tnpc,distance=..32] run return 0
scoreboard players set #cw rpg_bg 0
execute if entity @e[type=minecraft:marker,tag=rpg.tw.c,scores={rpg_tw_id=10},distance=..130] run scoreboard players set #cw rpg_bg 1
execute if entity @e[type=minecraft:marker,tag=rpg.tw.c,scores={rpg_tw_id=20},distance=..130] run scoreboard players set #cw rpg_bg 1
execute if score #cw rpg_bg matches 1 run function rpg:bossgen/heresy/add_3
