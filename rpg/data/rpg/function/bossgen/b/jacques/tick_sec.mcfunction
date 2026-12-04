execute if score #st_jacques rpg_bg matches 1 run return run function rpg:bossgen/b/jacques/st_retry
execute if score #st_jacques rpg_bg matches 2 run return run function rpg:bossgen/b/jacques/st_omen
execute if score #st_jacques rpg_bg matches 3 run return run function rpg:bossgen/b/jacques/st_announce
execute if score #st_jacques rpg_bg matches 5 run return run function rpg:bossgen/b/jacques/st_active
execute if score #fight rpg_jq matches 1 run return 0
execute if score #qw_jacques rpg_bg matches 1.. run return run scoreboard players remove #qw_jacques rpg_bg 1
execute if score #q1_jacques rpg_bg matches 1.. run function rpg:bossgen/b/jacques/pop_queue
