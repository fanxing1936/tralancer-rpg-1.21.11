execute unless score @s rpg_ob matches 100 run return run advancement revoke @s only rpg:guide_hooks/got_pactbook
execute unless entity @s[tag=rpg.gd.h_init] run function rpg:guide/hooks/init_player
execute if score @s rpg_pact matches 1.. run return 0
function rpg:guide/tip/pactbook
