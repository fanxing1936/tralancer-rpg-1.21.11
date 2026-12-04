execute if score #th_lit1 rpg_bg matches 1 as @a if score @s rpg_bg_id = #th_h1 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.1.1,limit=1] run function rpg:bossgen/throne/step_1_1
execute if score #th_lit1 rpg_bg matches 2 as @a if score @s rpg_bg_id = #th_h1 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.1.2,limit=1] run function rpg:bossgen/throne/step_1_2
execute if score #th_lit1 rpg_bg matches 3 as @a if score @s rpg_bg_id = #th_h1 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.1.3,limit=1] run function rpg:bossgen/throne/step_1_3
execute if score #th_lit1 rpg_bg matches 4 as @a if score @s rpg_bg_id = #th_h1 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.1.4,limit=1] run function rpg:bossgen/throne/step_1_4
execute if score #th_lit1 rpg_bg matches 5 as @a if score @s rpg_bg_id = #th_h1 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.1.5,limit=1] run function rpg:bossgen/throne/step_1_5
execute if score #th_lit1 rpg_bg matches 6 as @a if score @s rpg_bg_id = #th_h1 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.1.6,limit=1] run function rpg:bossgen/throne/step_1_6
execute if score #th_lit1 rpg_bg matches 7 as @a if score @s rpg_bg_id = #th_h1 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.1.7,limit=1] run function rpg:bossgen/throne/step_1_7
scoreboard players add #th_lit1 rpg_bg 1
execute if score #th_lit1 rpg_bg matches 8.. run function rpg:bossgen/throne/summon_1
