scoreboard players set #keep rpg_bg 0
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.usurper,limit=1] as @a[distance=..64,gamemode=!spectator] if score @s rpg_bg_id = #h_usurper rpg_bg if dimension minecraft:overworld run scoreboard players set #keep rpg_bg 1
execute if score #keep rpg_bg matches 0 run return run function rpg:bossgen/b/usurper/omen_cancel
scoreboard players add #el_usurper rpg_bg 20
execute as @a if score @s rpg_bg_id = #h_usurper rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.drop.usurper,limit=1] run function rpg:bossgen/b/usurper/omen_tick_at
scoreboard players remove #tm_usurper rpg_bg 1
execute if score #tm_usurper rpg_bg matches ..0 as @a if score @s rpg_bg_id = #h_usurper rpg_bg run function rpg:bossgen/b/usurper/announce_begin
