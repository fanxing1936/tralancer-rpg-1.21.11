execute if score #th_lit4 rpg_bg matches 1 as @a if score @s rpg_bg_id = #th_h4 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.4.1,limit=1] run function rpg:bossgen/throne/step_4_1
execute if score #th_lit4 rpg_bg matches 2 as @a if score @s rpg_bg_id = #th_h4 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.4.2,limit=1] run function rpg:bossgen/throne/step_4_2
execute if score #th_lit4 rpg_bg matches 3 as @a if score @s rpg_bg_id = #th_h4 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.4.3,limit=1] run function rpg:bossgen/throne/step_4_3
execute if score #th_lit4 rpg_bg matches 4 as @a if score @s rpg_bg_id = #th_h4 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.4.4,limit=1] run function rpg:bossgen/throne/step_4_4
execute if score #th_lit4 rpg_bg matches 5 as @a if score @s rpg_bg_id = #th_h4 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.4.5,limit=1] run function rpg:bossgen/throne/step_4_5
execute if score #th_lit4 rpg_bg matches 6 as @a if score @s rpg_bg_id = #th_h4 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.4.6,limit=1] run function rpg:bossgen/throne/step_4_6
execute if score #th_lit4 rpg_bg matches 7 as @a if score @s rpg_bg_id = #th_h4 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.4.7,limit=1] run function rpg:bossgen/throne/step_4_7
scoreboard players add #th_lit4 rpg_bg 1
execute if score #th_lit4 rpg_bg matches 8.. run function rpg:bossgen/throne/summon_4
