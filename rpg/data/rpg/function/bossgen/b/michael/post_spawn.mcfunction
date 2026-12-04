tag @e[type=minecraft:vindicator,tag=rpg.mkb,tag=!rpg.mk.preview] add rpg.bg.m.michael
execute as @e[type=minecraft:vindicator,tag=rpg.mkb,tag=!rpg.mk.preview] run scoreboard players operation @s rpg_bg_seq = #seq_michael rpg_bg
tag @e[type=minecraft:marker,tag=rpg.mkb.center,limit=1,predicate=!rpg:in_prologue] add rpg.bg.m.michael
execute as @e[type=minecraft:marker,tag=rpg.mkb.center,limit=1,predicate=!rpg:in_prologue] run scoreboard players operation @s rpg_bg_seq = #seq_michael rpg_bg
function rpg:bossgen/b/michael/apply_shield
execute as @a[distance=..64,gamemode=!spectator] run function rpg:bossgen/met/michael
scoreboard players operation #cd_michael rpg_bg = #now rpg_bg
scoreboard players add #cd_michael rpg_bg 48000
execute as @a if score @s rpg_bg_id = #h_michael rpg_bg run function rpg:bossgen/b/michael/set_pcd
