execute if score @s rpg_art_msg > #now rpg_art run return 0
scoreboard players operation @s rpg_art_msg = #now rpg_art
scoreboard players add @s rpg_art_msg 6
playsound minecraft:block.dispenser.fail player @s ~ ~ ~ 0.4 1.6
