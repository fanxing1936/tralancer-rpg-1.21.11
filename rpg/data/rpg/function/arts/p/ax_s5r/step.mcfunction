particle minecraft:crit ~ ~ ~ 0.05 0.05 0.05 0 2
execute as @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..1.3] at @s run function rpg:arts/p/ax_s5r/hit
scoreboard players remove #r rpg_art 1
execute if entity @a[tag=rpg.art.me,distance=..2] run return 0
execute unless block ~ ~ ~ #rpg:arts/pass run return 0
execute if score #r rpg_art matches ..0 run return 0
execute facing entity @a[tag=rpg.art.me,limit=1] eyes positioned ^ ^ ^0.5 run function rpg:arts/p/ax_s5r/step
