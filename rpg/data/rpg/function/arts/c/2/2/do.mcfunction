function rpg:arts/rep/3
scoreboard players set @s rpg_art_rep 5
scoreboard players set @s rpg_art_repm 3
scoreboard players set @s rpg_art_repi 4
scoreboard players operation @s rpg_art_rept = #now rpg_art
scoreboard players add @s rpg_art_rept 4
scoreboard players operation @s rpg_art_rb = #base rpg_art
scoreboard players operation @s rpg_art_rc = #cb rpg_art
