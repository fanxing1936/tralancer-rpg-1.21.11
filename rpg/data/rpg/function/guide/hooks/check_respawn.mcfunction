execute store result score #hp rpg_gd run data get entity @s Health
execute unless score #hp rpg_gd matches 1.. run return 0
tag @s remove rpg.gd.just_died
execute unless entity @s[tag=rpg.gd.h_init] run function rpg:guide/hooks/init_player
execute if score @s rpg_ob matches 100 run function rpg:guide/tip/death
