scoreboard players set @s rpg_lub_ent 30
tag @s add rpg.lub.entangled
attribute @s minecraft:movement_speed modifier remove rpg:luf_entangle
attribute @s minecraft:movement_speed modifier add rpg:luf_entangle -1 add_multiplied_total
function rpg:lucifer_boss/hit/deal {a:4,t:"minecraft:magic"}
