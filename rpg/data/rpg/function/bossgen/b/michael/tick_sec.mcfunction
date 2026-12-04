execute if score #st_michael rpg_bg matches 1 run return run function rpg:bossgen/b/michael/st_retry
execute if score #st_michael rpg_bg matches 2 run return run function rpg:bossgen/b/michael/st_omen
execute if score #st_michael rpg_bg matches 3 run return run function rpg:bossgen/b/michael/st_announce
execute if score #st_michael rpg_bg matches 5 run return run function rpg:bossgen/b/michael/st_active
execute if score #fight rpg_mk matches 1 run return 0
execute if score #qw_michael rpg_bg matches 1.. run return run scoreboard players remove #qw_michael rpg_bg 1
execute if score #q1_michael rpg_bg matches 1.. run function rpg:bossgen/b/michael/pop_queue
