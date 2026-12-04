execute if score #st_pope rpg_bg matches 1 run return run function rpg:bossgen/b/pope/st_retry
execute if score #st_pope rpg_bg matches 2 run return run function rpg:bossgen/b/pope/st_omen
execute if score #st_pope rpg_bg matches 3 run return run function rpg:bossgen/b/pope/st_announce
execute if score #st_pope rpg_bg matches 5 run return run function rpg:bossgen/b/pope/st_active
execute if score #stage rpg_pf matches 1.. run return 0
execute if score #qw_pope rpg_bg matches 1.. run return run scoreboard players remove #qw_pope rpg_bg 1
execute if score #q1_pope rpg_bg matches 1.. run function rpg:bossgen/b/pope/pop_queue
