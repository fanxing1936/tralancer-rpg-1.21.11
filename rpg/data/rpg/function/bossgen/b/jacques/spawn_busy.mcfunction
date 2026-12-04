kill @e[type=minecraft:marker,tag=rpg.bg.drop.jacques]
scoreboard players set #st_jacques rpg_bg 0
execute as @a if score @s rpg_bg_id = #h_jacques rpg_bg run function rpg:bossgen/b/jacques/requeue
scoreboard players set #h_jacques rpg_bg 0
