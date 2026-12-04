function rpg:bossgen/verdict/any_5
execute if entity @s[tag=rpg.bg.sl.5] run return 0
tag @s add rpg.bg.sl.5
scoreboard players add @s rpg_bg_slm 16
scoreboard players add @s rpg_bg_slc 1
execute if score @s rpg_bg_slc matches 3.. unless entity @s[tag=rpg.bg.got_ring] run function rpg:bossgen/verdict/grant_ring
