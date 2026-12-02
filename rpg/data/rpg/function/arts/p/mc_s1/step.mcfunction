execute if entity @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..1.6,limit=1] run return 0
execute positioned ^ ^ ^0.5 if block ~ ~ ~ #rpg:arts/pass if block ~ ~1 ~ #rpg:arts/pass run function rpg:arts/p/mc_s1/move
