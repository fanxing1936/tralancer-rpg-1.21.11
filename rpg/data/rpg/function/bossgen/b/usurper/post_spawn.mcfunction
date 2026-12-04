tag @e[type=minecraft:vindicator,tag=rpg.usb] add rpg.bg.m.usurper
execute as @e[type=minecraft:vindicator,tag=rpg.usb] run scoreboard players operation @s rpg_bg_seq = #seq_usurper rpg_bg
tag @e[type=minecraft:marker,tag=rpg.usb.center,limit=1] add rpg.bg.m.usurper
execute as @e[type=minecraft:marker,tag=rpg.usb.center,limit=1] run scoreboard players operation @s rpg_bg_seq = #seq_usurper rpg_bg
function rpg:bossgen/b/usurper/apply_shield
execute as @a[distance=..64,gamemode=!spectator] run function rpg:bossgen/met/usurper
execute as @a if score @s rpg_bg_id = #h_usurper rpg_bg run function rpg:bossgen/b/usurper/set_pcd
