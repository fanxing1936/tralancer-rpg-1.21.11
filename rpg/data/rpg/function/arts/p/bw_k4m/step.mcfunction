scoreboard players remove #r rpg_art 1
execute if entity @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..1.2,limit=1] run return run function rpg:arts/p/bw_k4m/at
execute unless block ~ ~ ~ #rpg:arts/pass run return run function rpg:arts/p/bw_k4m/at
execute if score #r rpg_art matches ..0 run return run function rpg:arts/p/bw_k4m/at
execute positioned ^ ^ ^0.5 run function rpg:arts/p/bw_k4m/step
