tag @e[type=minecraft:vindicator,tag=rpg.jqb,tag=!rpg.jqb.preview] add rpg.bg.m.jacques
execute as @e[type=minecraft:vindicator,tag=rpg.jqb,tag=!rpg.jqb.preview] run scoreboard players operation @s rpg_bg_seq = #seq_jacques rpg_bg
tag @e[type=minecraft:marker,tag=rpg.jqb.center,limit=1] add rpg.bg.m.jacques
execute as @e[type=minecraft:marker,tag=rpg.jqb.center,limit=1] run scoreboard players operation @s rpg_bg_seq = #seq_jacques rpg_bg
function rpg:bossgen/b/jacques/apply_shield
execute as @a[distance=..64,gamemode=!spectator] run function rpg:bossgen/met/jacques
execute if score #via_jacques rpg_bg matches 2 run function rpg:bossgen/jacques/spawn_escort
scoreboard players operation #cd_jacques rpg_bg = #now rpg_bg
scoreboard players add #cd_jacques rpg_bg 24000
execute as @a if score @s rpg_bg_id = #h_jacques rpg_bg run function rpg:bossgen/b/jacques/set_pcd
