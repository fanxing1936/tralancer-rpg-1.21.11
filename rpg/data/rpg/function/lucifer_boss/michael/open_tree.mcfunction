function rpg:lucifer_fight/cancel
tag @s add rpg.lub.m2_open
scoreboard players set @s rpg_lub_m2 120
function rpg:lucifer_fight/hold
attribute @s minecraft:armor modifier remove rpg:lu2f_open
attribute @s minecraft:armor modifier add rpg:lu2f_open -1 add_multiplied_total
function rpg:lucifer_p2/play/jungleabomination_vulnerablefall
