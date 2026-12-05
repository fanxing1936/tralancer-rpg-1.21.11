scoreboard players remove @s rpg_lub_ent 1
execute if score @s rpg_lub_ent matches 1.. run return 0
tag @s remove rpg.lub.entangled
attribute @s minecraft:movement_speed modifier remove rpg:luf_entangle
