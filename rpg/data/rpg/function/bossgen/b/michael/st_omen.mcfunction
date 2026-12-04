scoreboard players set #keep rpg_bg 0
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.michael,limit=1] as @a[distance=..64,gamemode=!spectator] if score @s rpg_bg_id = #h_michael rpg_bg if dimension minecraft:overworld run scoreboard players set #keep rpg_bg 1
execute if score #keep rpg_bg matches 0 run return run function rpg:bossgen/b/michael/omen_cancel
scoreboard players add #el_michael rpg_bg 20
execute as @a if score @s rpg_bg_id = #h_michael rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.drop.michael,limit=1] run function rpg:bossgen/b/michael/omen_tick_at
scoreboard players remove #tm_michael rpg_bg 1
execute if score #tm_michael rpg_bg matches ..0 as @a if score @s rpg_bg_id = #h_michael rpg_bg run function rpg:bossgen/b/michael/announce_begin
