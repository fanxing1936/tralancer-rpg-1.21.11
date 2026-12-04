execute unless score @s rpg_ob matches 100 run return run advancement revoke @s only rpg:guide_hooks/got_stone
execute unless entity @s[tag=rpg.gd.h_init] run function rpg:guide/hooks/init_player
function rpg:guide/tip/stone
