scoreboard players set #found rpg_bg 0
execute as @a if score @s rpg_bg_id = #h_saul rpg_bg run scoreboard players set #found rpg_bg 1
execute if score #found rpg_bg matches 0 run return run function rpg:bossgen/b/saul/omen_cancel
scoreboard players remove #tm_saul rpg_bg 1
execute if score #tm_saul rpg_bg matches 1.. run return 0
execute as @a if score @s rpg_bg_id = #h_saul rpg_bg at @s run function rpg:bossgen/b/saul/try_place
