scoreboard objectives add rpg_art_mz dummy
attribute @s minecraft:armor modifier remove rpg:arts_ax_h2
attribute @s minecraft:armor_toughness modifier remove rpg:arts_ax_h2
attribute @s minecraft:armor modifier add rpg:arts_ax_h2 -0.3 add_multiplied_total
attribute @s minecraft:armor_toughness modifier add rpg:arts_ax_h2 -0.3 add_multiplied_total
tag @s add rpg.art.t_ax_h2
scoreboard players operation @s rpg_art_mz = #now rpg_art
scoreboard players add @s rpg_art_mz 100
schedule function rpg:arts/p/ax_h2/sweep 10t replace
