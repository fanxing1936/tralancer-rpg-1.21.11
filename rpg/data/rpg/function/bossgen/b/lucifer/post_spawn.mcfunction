tag @e[type=minecraft:vindicator,tag=rpg.lub] add rpg.bg.m.lucifer
execute as @e[type=minecraft:vindicator,tag=rpg.lub] run scoreboard players operation @s rpg_bg_seq = #seq_lucifer rpg_bg
tag @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] add rpg.bg.m.lucifer
execute as @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run scoreboard players operation @s rpg_bg_seq = #seq_lucifer rpg_bg
function rpg:bossgen/b/lucifer/apply_shield
execute as @a[distance=..64,gamemode=!spectator] run function rpg:bossgen/met/lucifer
execute as @a if score @s rpg_bg_id = #h_lucifer rpg_bg run function rpg:bossgen/b/lucifer/set_pcd
