execute if score #st_saul rpg_bg matches 1 run return run function rpg:bossgen/b/saul/st_retry
execute if score #st_saul rpg_bg matches 2 run return run function rpg:bossgen/b/saul/st_omen
execute if score #st_saul rpg_bg matches 3 run return run function rpg:bossgen/b/saul/st_announce
execute if score #st_saul rpg_bg matches 5 run return run function rpg:bossgen/b/saul/st_active
execute if score #fight rpg_sl matches 1 run return 0
execute if score #qw_saul rpg_bg matches 1.. run return run scoreboard players remove #qw_saul rpg_bg 1
execute if score #q1_saul rpg_bg matches 1.. run function rpg:bossgen/b/saul/pop_queue
