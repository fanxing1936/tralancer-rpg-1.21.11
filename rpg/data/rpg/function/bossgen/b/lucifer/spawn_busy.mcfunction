kill @e[type=minecraft:marker,tag=rpg.bg.drop.lucifer]
scoreboard players set #st_lucifer rpg_bg 0
execute as @a if score @s rpg_bg_id = #h_lucifer rpg_bg run function rpg:bossgen/b/lucifer/requeue
scoreboard players set #h_lucifer rpg_bg 0
