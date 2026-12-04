execute if score #st_usurper rpg_bg matches 1 run return run function rpg:bossgen/b/usurper/st_retry
execute if score #st_usurper rpg_bg matches 2 run return run function rpg:bossgen/b/usurper/st_omen
execute if score #st_usurper rpg_bg matches 3 run return run function rpg:bossgen/b/usurper/st_announce
execute if score #st_usurper rpg_bg matches 5 run return run function rpg:bossgen/b/usurper/st_active
execute if score #fight rpg_ub matches 1 run return 0
execute if score #qw_usurper rpg_bg matches 1.. run return run scoreboard players remove #qw_usurper rpg_bg 1
execute if score #q1_usurper rpg_bg matches 1.. run function rpg:bossgen/b/usurper/pop_queue
