scoreboard players set #keep rpg_bg 0
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.jacques,limit=1] as @a[distance=..64,gamemode=!spectator] if score @s rpg_bg_id = #h_jacques rpg_bg if dimension minecraft:overworld run scoreboard players set #keep rpg_bg 1
execute if score #keep rpg_bg matches 0 run return run function rpg:bossgen/b/jacques/omen_cancel
scoreboard players add #el_jacques rpg_bg 20
execute as @a if score @s rpg_bg_id = #h_jacques rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.drop.jacques,limit=1] run function rpg:bossgen/b/jacques/omen_tick_at
scoreboard players remove #tm_jacques rpg_bg 1
execute if score #tm_jacques rpg_bg matches ..0 as @a if score @s rpg_bg_id = #h_jacques rpg_bg run function rpg:bossgen/b/jacques/announce_begin
