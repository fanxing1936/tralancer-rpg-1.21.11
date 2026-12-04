tag @e[type=minecraft:vindicator,tag=rpg.slb,tag=!rpg.slb.preview] add rpg.bg.m.saul
execute as @e[type=minecraft:vindicator,tag=rpg.slb,tag=!rpg.slb.preview] run scoreboard players operation @s rpg_bg_seq = #seq_saul rpg_bg
tag @e[type=minecraft:marker,tag=rpg.slb.center,limit=1] add rpg.bg.m.saul
execute as @e[type=minecraft:marker,tag=rpg.slb.center,limit=1] run scoreboard players operation @s rpg_bg_seq = #seq_saul rpg_bg
function rpg:bossgen/b/saul/apply_shield
execute as @a[distance=..64,gamemode=!spectator] run function rpg:bossgen/met/saul
scoreboard players operation #cd_saul rpg_bg = #now rpg_bg
scoreboard players add #cd_saul rpg_bg 24000
execute as @a if score @s rpg_bg_id = #h_saul rpg_bg run function rpg:bossgen/b/saul/set_pcd
