scoreboard players set #mx_go rpg_art 0
execute as @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..6,limit=1,sort=nearest] at @s run function rpg:arts/p/dg_k1/t
tag @e[tag=rpg.art.hit] remove rpg.art.hit
