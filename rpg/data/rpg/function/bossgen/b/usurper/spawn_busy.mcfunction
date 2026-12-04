kill @e[type=minecraft:marker,tag=rpg.bg.drop.usurper]
scoreboard players set #st_usurper rpg_bg 0
execute as @a if score @s rpg_bg_id = #h_usurper rpg_bg run function rpg:bossgen/b/usurper/requeue
scoreboard players set #h_usurper rpg_bg 0
