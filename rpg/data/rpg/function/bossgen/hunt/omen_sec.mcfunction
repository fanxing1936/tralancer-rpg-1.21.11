scoreboard players add #hunt_el rpg_bg 20
execute as @a if score @s rpg_bg_id = #h_hunt rpg_bg at @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] run function rpg:bossgen/hunt/omen_fx
scoreboard players remove #hunt_tm rpg_bg 1
execute if score #hunt_tm rpg_bg matches 5 as @a if score @s rpg_bg_id = #h_hunt rpg_bg at @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] run function rpg:bossgen/hunt/announce_fx
execute if score #hunt_tm rpg_bg matches ..0 run function rpg:bossgen/hunt/spawn
