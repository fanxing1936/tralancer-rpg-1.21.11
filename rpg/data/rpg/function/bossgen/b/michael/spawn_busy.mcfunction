kill @e[type=minecraft:marker,tag=rpg.bg.drop.michael]
scoreboard players set #st_michael rpg_bg 0
execute as @a if score @s rpg_bg_id = #h_michael rpg_bg run function rpg:bossgen/b/michael/requeue
scoreboard players set #h_michael rpg_bg 0
