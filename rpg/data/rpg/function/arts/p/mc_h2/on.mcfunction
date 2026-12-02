scoreboard objectives add rpg_art_mk dummy
attribute @s minecraft:knockback_resistance modifier remove rpg:arts_mc_h2
attribute @s minecraft:knockback_resistance modifier add rpg:arts_mc_h2 1.0 add_value
tag @s add rpg.art.t_mc_h2
scoreboard players operation @s rpg_art_mk = #now rpg_art
scoreboard players add @s rpg_art_mk 80
schedule function rpg:arts/p/mc_h2/sweep 10t replace
