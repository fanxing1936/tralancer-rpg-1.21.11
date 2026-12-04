kill @e[type=minecraft:marker,tag=rpg.bg.drop.pope]
scoreboard players set #st_pope rpg_bg 0
execute as @a if score @s rpg_bg_id = #h_pope rpg_bg run function rpg:bossgen/b/pope/requeue
scoreboard players set #h_pope rpg_bg 0
