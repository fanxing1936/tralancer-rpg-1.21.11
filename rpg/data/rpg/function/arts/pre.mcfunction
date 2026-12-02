tag @s add rpg.art.me
scoreboard players set #air rpg_art 0
execute if predicate rpg:arts/air run scoreboard players set #air rpg_art 1
execute store result score #base rpg_art run attribute @s minecraft:attack_damage get 10
execute if score @s rpg_art_cls matches 6..7 run function rpg:arts/base_ranged
