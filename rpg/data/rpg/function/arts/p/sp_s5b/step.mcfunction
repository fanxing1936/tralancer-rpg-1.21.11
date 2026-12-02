particle minecraft:crit ~ ~ ~ 0.02 0.02 0.02 0 1
execute as @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..1] at @s run function rpg:arts/p/sp_s5b/hit
scoreboard players remove #rg_n rpg_art 1
execute if entity @a[tag=rpg.art.me,limit=1,distance=..2.2] run return 0
execute if score #rg_n rpg_art matches ..0 run return 0
execute positioned ^ ^ ^0.5 run function rpg:arts/p/sp_s5b/step
