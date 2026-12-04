scoreboard players set #keep rpg_bg 0
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.pope,limit=1] as @a[distance=..64,gamemode=!spectator] if score @s rpg_bg_id = #h_pope rpg_bg if dimension minecraft:overworld run scoreboard players set #keep rpg_bg 1
execute if score #keep rpg_bg matches 0 run return run function rpg:bossgen/b/pope/omen_cancel
scoreboard players add #el_pope rpg_bg 20
execute as @a if score @s rpg_bg_id = #h_pope rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.drop.pope,limit=1] run function rpg:bossgen/b/pope/omen_tick_at
scoreboard players remove #tm_pope rpg_bg 1
execute if score #tm_pope rpg_bg matches ..0 as @a if score @s rpg_bg_id = #h_pope rpg_bg run function rpg:bossgen/b/pope/announce_begin
