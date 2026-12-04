tag @e[type=minecraft:vindicator,tag=rpg.pf.boss] add rpg.bg.m.pope
execute as @e[type=minecraft:vindicator,tag=rpg.pf.boss] run scoreboard players operation @s rpg_bg_seq = #seq_pope rpg_bg
tag @e[type=minecraft:marker,tag=rpg.pf.center,limit=1] add rpg.bg.m.pope
execute as @e[type=minecraft:marker,tag=rpg.pf.center,limit=1] run scoreboard players operation @s rpg_bg_seq = #seq_pope rpg_bg
function rpg:bossgen/b/pope/apply_shield
execute as @a[distance=..64,gamemode=!spectator] run function rpg:bossgen/met/pope
execute as @a if score @s rpg_bg_id = #h_pope rpg_bg run function rpg:bossgen/b/pope/set_pcd
