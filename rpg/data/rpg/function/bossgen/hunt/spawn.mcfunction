execute as @a if score @s rpg_bg_id = #h_hunt rpg_bg at @s run tp @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] ~4 ~ ~4
execute at @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] positioned over motion_blocking_no_leaves run function rpg:bossgen/hunt/spawn_at
scoreboard players set #hunt_st rpg_bg 2
scoreboard players set #hunt_tm rpg_bg 180
