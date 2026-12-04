execute if score #th_lit3 rpg_bg matches 1 as @a if score @s rpg_bg_id = #th_h3 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.3.1,limit=1] run function rpg:bossgen/throne/step_3_1
execute if score #th_lit3 rpg_bg matches 2 as @a if score @s rpg_bg_id = #th_h3 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.3.2,limit=1] run function rpg:bossgen/throne/step_3_2
execute if score #th_lit3 rpg_bg matches 3 as @a if score @s rpg_bg_id = #th_h3 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.3.3,limit=1] run function rpg:bossgen/throne/step_3_3
execute if score #th_lit3 rpg_bg matches 4 as @a if score @s rpg_bg_id = #th_h3 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.3.4,limit=1] run function rpg:bossgen/throne/step_3_4
execute if score #th_lit3 rpg_bg matches 5 as @a if score @s rpg_bg_id = #th_h3 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.3.5,limit=1] run function rpg:bossgen/throne/step_3_5
execute if score #th_lit3 rpg_bg matches 6 as @a if score @s rpg_bg_id = #th_h3 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.3.6,limit=1] run function rpg:bossgen/throne/step_3_6
execute if score #th_lit3 rpg_bg matches 7 as @a if score @s rpg_bg_id = #th_h3 rpg_bg at @e[type=minecraft:marker,tag=rpg.bg.tp.3.7,limit=1] run function rpg:bossgen/throne/step_3_7
scoreboard players add #th_lit3 rpg_bg 1
execute if score #th_lit3 rpg_bg matches 8.. run function rpg:bossgen/throne/summon_3
