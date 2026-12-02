execute if entity @s[nbt={active_effects:[{id:"minecraft:night_vision",amplifier:4b}]}] run scoreboard players add #cb rpg_art 50
function rpg:arts/rep/11
scoreboard players set @s rpg_art_rep 2
scoreboard players set @s rpg_art_repm 11
scoreboard players set @s rpg_art_repi 4
scoreboard players operation @s rpg_art_rept = #now rpg_art
scoreboard players add @s rpg_art_rept 4
scoreboard players operation @s rpg_art_rb = #base rpg_art
scoreboard players operation @s rpg_art_rc = #cb rpg_art
