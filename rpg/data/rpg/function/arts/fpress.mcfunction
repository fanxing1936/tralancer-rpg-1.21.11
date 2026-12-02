execute if score @s rpg_art_fw >= #now rpg_art run return run function rpg:arts/fdouble
scoreboard players operation @s rpg_art_fw = #now rpg_art
scoreboard players add @s rpg_art_fw 6
