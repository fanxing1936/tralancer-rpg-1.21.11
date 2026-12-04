kill @e[type=minecraft:marker,tag=rpg.bg.drop.saul]
scoreboard players set #st_saul rpg_bg 0
execute as @a if score @s rpg_bg_id = #h_saul rpg_bg run function rpg:bossgen/b/saul/requeue
scoreboard players set #h_saul rpg_bg 0
