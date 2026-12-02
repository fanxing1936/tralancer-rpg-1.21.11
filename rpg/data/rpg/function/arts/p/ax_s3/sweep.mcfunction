execute as @e[tag=rpg.art.t_ax_s3] if score @s rpg_art_ma <= #now rpg_art run function rpg:arts/p/ax_s3/off
execute if entity @e[tag=rpg.art.t_ax_s3,limit=1] run schedule function rpg:arts/p/ax_s3/sweep 10t replace
