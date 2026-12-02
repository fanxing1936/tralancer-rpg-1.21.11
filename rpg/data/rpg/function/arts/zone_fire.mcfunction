scoreboard players set @s rpg_art_zt 0
scoreboard players operation #base rpg_art = @s rpg_art_zb
scoreboard players operation #cb rpg_art = @s rpg_art_zc
scoreboard players operation #zo rpg_art = @s rpg_art_zo
execute as @a if score @s rpg_fg_id = #zo rpg_art run tag @s add rpg.art.me
execute if score @s rpg_art_zm matches 1 run function rpg:arts/z/1
execute if score @s rpg_art_zm matches 2 run function rpg:arts/z/2
execute if score @s rpg_art_zm matches 3 run function rpg:arts/z/3
execute if score @s rpg_art_zm matches 4 run function rpg:arts/z/4
execute if score @s rpg_art_zm matches 5 run function rpg:arts/z/5
execute if score @s rpg_art_zm matches 6 run function rpg:arts/z/6
execute if score @s rpg_art_zm matches 7 run function rpg:arts/z/7
execute if score @s rpg_art_zm matches 8 run function rpg:arts/z/8
execute if score @s rpg_art_zm matches 9 run function rpg:arts/z/9
execute if score @s rpg_art_zm matches 10 run function rpg:arts/z/10
execute if score @s rpg_art_zm matches 11 run function rpg:arts/z/11
execute if score @s rpg_art_zm matches 12 run function rpg:arts/z/12
execute if score @s rpg_art_zm matches 13 run function rpg:arts/z/13
execute if score @s rpg_art_zm matches 14 run function rpg:arts/z/14
execute if score @s rpg_art_zm matches 15 run function rpg:arts/z/15
execute if score @s rpg_art_zm matches 16 run function rpg:arts/z/16
execute if score @s rpg_art_zm matches 17 run function rpg:arts/z/17
execute if score @s rpg_art_zm matches 18 run function rpg:arts/z/18
execute if score @s rpg_art_zm matches 19 run function rpg:arts/z/19
tag @a[tag=rpg.art.me] remove rpg.art.me
