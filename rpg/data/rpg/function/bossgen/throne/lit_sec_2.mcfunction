execute if score #th_lit2 rpg_bg matches 1 as @a if score @s rpg_bg_id = #th_h2 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.2.1,limit=1] run function rpg:bossgen/throne/step_2_1
execute if score #th_lit2 rpg_bg matches 2 as @a if score @s rpg_bg_id = #th_h2 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.2.2,limit=1] run function rpg:bossgen/throne/step_2_2
execute if score #th_lit2 rpg_bg matches 3 as @a if score @s rpg_bg_id = #th_h2 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.2.3,limit=1] run function rpg:bossgen/throne/step_2_3
execute if score #th_lit2 rpg_bg matches 4 as @a if score @s rpg_bg_id = #th_h2 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.2.4,limit=1] run function rpg:bossgen/throne/step_2_4
execute if score #th_lit2 rpg_bg matches 5 as @a if score @s rpg_bg_id = #th_h2 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.2.5,limit=1] run function rpg:bossgen/throne/step_2_5
execute if score #th_lit2 rpg_bg matches 6 as @a if score @s rpg_bg_id = #th_h2 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.2.6,limit=1] run function rpg:bossgen/throne/step_2_6
execute if score #th_lit2 rpg_bg matches 7 as @a if score @s rpg_bg_id = #th_h2 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.2.7,limit=1] run function rpg:bossgen/throne/step_2_7
scoreboard players add #th_lit2 rpg_bg 1
execute if score #th_lit2 rpg_bg matches 8.. run function rpg:bossgen/throne/summon_2
