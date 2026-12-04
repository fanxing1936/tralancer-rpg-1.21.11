execute unless score #daytime rpg_bg matches 13000..23000 run return 0
execute if score #st_jacques rpg_bg matches 1.. run return 0
execute if score #fight rpg_jq matches 1 run return 0
execute if score #cd_jacques rpg_bg > #now rpg_bg run return 0
execute in minecraft:overworld as @e[type=minecraft:marker,tag=rpg.tw.c,scores={rpg_tw_id=21..22}] at @s run function rpg:bossgen/jacques/lair_check_at
execute in minecraft:overworld as @e[type=minecraft:marker,tag=rpg.bg.outpost] at @s run function rpg:bossgen/jacques/lair_check_outpost
