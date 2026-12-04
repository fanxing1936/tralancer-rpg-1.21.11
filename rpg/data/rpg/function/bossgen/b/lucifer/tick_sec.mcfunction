execute if score #st_lucifer rpg_bg matches 1 run return run function rpg:bossgen/b/lucifer/st_retry
execute if score #st_lucifer rpg_bg matches 2 run return run function rpg:bossgen/b/lucifer/st_omen
execute if score #st_lucifer rpg_bg matches 3 run return run function rpg:bossgen/b/lucifer/st_announce
execute if score #st_lucifer rpg_bg matches 5 run return run function rpg:bossgen/b/lucifer/st_active
execute if score #fight rpg_lub matches 1 run return 0
execute if score #qw_lucifer rpg_bg matches 1.. run return run scoreboard players remove #qw_lucifer rpg_bg 1
execute if score #q1_lucifer rpg_bg matches 1.. run function rpg:bossgen/b/lucifer/pop_queue
