scoreboard players remove @s rpg_gd_kt 1
execute if score @s rpg_gd_kt matches 1.. run return 0
tag @s remove rpg.gd.keys_pend
function rpg:guide/keys_once
