execute if score #th_lit7 rpg_bg matches 1 as @a if score @s rpg_bg_id = #th_h7 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.7.1,limit=1] run function rpg:bossgen/throne/step_7_1
execute if score #th_lit7 rpg_bg matches 2 as @a if score @s rpg_bg_id = #th_h7 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.7.2,limit=1] run function rpg:bossgen/throne/step_7_2
execute if score #th_lit7 rpg_bg matches 3 as @a if score @s rpg_bg_id = #th_h7 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.7.3,limit=1] run function rpg:bossgen/throne/step_7_3
execute if score #th_lit7 rpg_bg matches 4 as @a if score @s rpg_bg_id = #th_h7 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.7.4,limit=1] run function rpg:bossgen/throne/step_7_4
execute if score #th_lit7 rpg_bg matches 5 as @a if score @s rpg_bg_id = #th_h7 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.7.5,limit=1] run function rpg:bossgen/throne/step_7_5
execute if score #th_lit7 rpg_bg matches 6 as @a if score @s rpg_bg_id = #th_h7 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.7.6,limit=1] run function rpg:bossgen/throne/step_7_6
execute if score #th_lit7 rpg_bg matches 7 as @a if score @s rpg_bg_id = #th_h7 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.7.7,limit=1] run function rpg:bossgen/throne/step_7_7
scoreboard players add #th_lit7 rpg_bg 1
execute if score #th_lit7 rpg_bg matches 8.. run function rpg:bossgen/throne/summon_7
