scoreboard objectives add rpg_art_ma dummy
attribute @s minecraft:armor modifier remove rpg:arts_ax_s3
attribute @s minecraft:armor modifier add rpg:arts_ax_s3 -0.5 add_multiplied_total
tag @s add rpg.art.t_ax_s3
scoreboard players operation @s rpg_art_ma = #now rpg_art
scoreboard players add @s rpg_art_ma 80
schedule function rpg:arts/p/ax_s3/sweep 10t replace
