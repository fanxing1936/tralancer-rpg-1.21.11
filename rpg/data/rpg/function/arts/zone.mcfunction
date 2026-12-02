scoreboard players set #zones rpg_art 1
scoreboard players remove @s rpg_art_zl 1
scoreboard players add @s rpg_art_zt 1
execute if score @s rpg_art_zt >= @s rpg_art_zp run function rpg:arts/zone_fire
execute if score @s rpg_art_zl matches ..0 run kill @s
