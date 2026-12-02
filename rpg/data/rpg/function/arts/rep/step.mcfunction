scoreboard players operation #base rpg_art = @s rpg_art_rb
scoreboard players operation #cb rpg_art = @s rpg_art_rc
tag @s add rpg.art.me
execute if score @s rpg_art_repm matches 1 run function rpg:arts/rep/1
execute if score @s rpg_art_repm matches 2 run function rpg:arts/rep/2
execute if score @s rpg_art_repm matches 3 run function rpg:arts/rep/3
execute if score @s rpg_art_repm matches 4 run function rpg:arts/rep/4
execute if score @s rpg_art_repm matches 5 run function rpg:arts/rep/5
execute if score @s rpg_art_repm matches 6 run function rpg:arts/rep/6
execute if score @s rpg_art_repm matches 7 run function rpg:arts/rep/7
execute if score @s rpg_art_repm matches 8 run function rpg:arts/rep/8
execute if score @s rpg_art_repm matches 9 run function rpg:arts/rep/9
execute if score @s rpg_art_repm matches 10 run function rpg:arts/rep/10
execute if score @s rpg_art_repm matches 11 run function rpg:arts/rep/11
execute if score @s rpg_art_repm matches 12 run function rpg:arts/rep/12
execute if score @s rpg_art_repm matches 13 run function rpg:arts/rep/13
execute if score @s rpg_art_repm matches 14 run function rpg:arts/rep/14
execute if score @s rpg_art_repm matches 15 run function rpg:arts/rep/15
execute if score @s rpg_art_repm matches 16 run function rpg:arts/rep/16
tag @s remove rpg.art.me
scoreboard players remove @s rpg_art_rep 1
scoreboard players operation @s rpg_art_rept += @s rpg_art_repi
