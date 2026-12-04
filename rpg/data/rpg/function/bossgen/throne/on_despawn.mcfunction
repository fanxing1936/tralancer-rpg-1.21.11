execute unless entity @s[tag=rpg.bg.throne_lord] run return 0
execute store result score #ehp rpg_bg run data get entity @s Health 1
execute if score #ehp rpg_bg matches ..0 run return 0
execute if score @s rpg_bg_th matches 1 run function rpg:bossgen/throne/save_ember_1
execute if score @s rpg_bg_th matches 2 run function rpg:bossgen/throne/save_ember_2
execute if score @s rpg_bg_th matches 3 run function rpg:bossgen/throne/save_ember_3
execute if score @s rpg_bg_th matches 4 run function rpg:bossgen/throne/save_ember_4
execute if score @s rpg_bg_th matches 5 run function rpg:bossgen/throne/save_ember_5
execute if score @s rpg_bg_th matches 6 run function rpg:bossgen/throne/save_ember_6
execute if score @s rpg_bg_th matches 7 run function rpg:bossgen/throne/save_ember_7
