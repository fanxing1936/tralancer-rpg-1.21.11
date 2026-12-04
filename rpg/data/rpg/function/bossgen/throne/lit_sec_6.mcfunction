execute if score #th_lit6 rpg_bg matches 1 as @a if score @s rpg_bg_id = #th_h6 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.6.1,limit=1] run function rpg:bossgen/throne/step_6_1
execute if score #th_lit6 rpg_bg matches 2 as @a if score @s rpg_bg_id = #th_h6 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.6.2,limit=1] run function rpg:bossgen/throne/step_6_2
execute if score #th_lit6 rpg_bg matches 3 as @a if score @s rpg_bg_id = #th_h6 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.6.3,limit=1] run function rpg:bossgen/throne/step_6_3
execute if score #th_lit6 rpg_bg matches 4 as @a if score @s rpg_bg_id = #th_h6 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.6.4,limit=1] run function rpg:bossgen/throne/step_6_4
execute if score #th_lit6 rpg_bg matches 5 as @a if score @s rpg_bg_id = #th_h6 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.6.5,limit=1] run function rpg:bossgen/throne/step_6_5
execute if score #th_lit6 rpg_bg matches 6 as @a if score @s rpg_bg_id = #th_h6 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.6.6,limit=1] run function rpg:bossgen/throne/step_6_6
execute if score #th_lit6 rpg_bg matches 7 as @a if score @s rpg_bg_id = #th_h6 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.6.7,limit=1] run function rpg:bossgen/throne/step_6_7
scoreboard players add #th_lit6 rpg_bg 1
execute if score #th_lit6 rpg_bg matches 8.. run function rpg:bossgen/throne/summon_6
