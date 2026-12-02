execute if score @s rpg_art_sd matches 1 run scoreboard players set #hi rpg_art 1
execute if score @s rpg_art_sd matches -1 run scoreboard players set #hi rpg_art 2
scoreboard players set @s rpg_art_sq 0
scoreboard players set @s rpg_art_sd 0
execute if score @s rpg_art_hi > #now rpg_art run return run scoreboard players set #hi rpg_art 0
scoreboard players operation @s rpg_art_hi = #now rpg_art
scoreboard players add @s rpg_art_hi 160
scoreboard players operation @s rpg_art_hn = #hi rpg_art
scoreboard players operation @s rpg_art_ht = #now rpg_art
scoreboard players add @s rpg_art_ht 40
