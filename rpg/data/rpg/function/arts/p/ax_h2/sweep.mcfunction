execute as @e[tag=rpg.art.t_ax_h2] if score @s rpg_art_mz <= #now rpg_art run function rpg:arts/p/ax_h2/off
execute if entity @e[tag=rpg.art.t_ax_h2,limit=1] run schedule function rpg:arts/p/ax_h2/sweep 10t replace
