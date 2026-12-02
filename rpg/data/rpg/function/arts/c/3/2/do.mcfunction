function rpg:arts/rep/5
scoreboard players set @s rpg_art_rep 1
scoreboard players set @s rpg_art_repm 5
scoreboard players set @s rpg_art_repi 10
scoreboard players operation @s rpg_art_rept = #now rpg_art
scoreboard players add @s rpg_art_rept 10
scoreboard players operation @s rpg_art_rb = #base rpg_art
scoreboard players operation @s rpg_art_rc = #cb rpg_art
