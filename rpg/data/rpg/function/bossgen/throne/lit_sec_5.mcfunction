execute if score #th_lit5 rpg_bg matches 1 as @a if score @s rpg_bg_id = #th_h5 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.5.1,limit=1] run function rpg:bossgen/throne/step_5_1
execute if score #th_lit5 rpg_bg matches 2 as @a if score @s rpg_bg_id = #th_h5 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.5.2,limit=1] run function rpg:bossgen/throne/step_5_2
execute if score #th_lit5 rpg_bg matches 3 as @a if score @s rpg_bg_id = #th_h5 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.5.3,limit=1] run function rpg:bossgen/throne/step_5_3
execute if score #th_lit5 rpg_bg matches 4 as @a if score @s rpg_bg_id = #th_h5 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.5.4,limit=1] run function rpg:bossgen/throne/step_5_4
execute if score #th_lit5 rpg_bg matches 5 as @a if score @s rpg_bg_id = #th_h5 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.5.5,limit=1] run function rpg:bossgen/throne/step_5_5
execute if score #th_lit5 rpg_bg matches 6 as @a if score @s rpg_bg_id = #th_h5 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.5.6,limit=1] run function rpg:bossgen/throne/step_5_6
execute if score #th_lit5 rpg_bg matches 7 as @a if score @s rpg_bg_id = #th_h5 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.5.7,limit=1] run function rpg:bossgen/throne/step_5_7
scoreboard players add #th_lit5 rpg_bg 1
execute if score #th_lit5 rpg_bg matches 8.. run function rpg:bossgen/throne/summon_5
