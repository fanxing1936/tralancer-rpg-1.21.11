scoreboard players remove @s rpg_lub_nf 1
execute if score @s rpg_lub_nf matches 1.. run return run scoreboard players set #nf_any rpg_lub 1
attribute @s minecraft:fall_damage_multiplier modifier remove rpg:lufinal_nofall
