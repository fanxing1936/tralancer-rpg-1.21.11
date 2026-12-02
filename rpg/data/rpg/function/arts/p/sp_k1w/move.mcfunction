tp @a[tag=rpg.art.me,limit=1] ~ ~ ~
particle dust{color:[1.0,0.8,0.2],scale:1} ~ ~1 ~ 0.1 0.2 0.1 0 1
execute as @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..1.3] at @s run function rpg:arts/p/sp_k1w/hit
scoreboard players remove #r rpg_art 1
execute if score #r rpg_art matches 1.. run function rpg:arts/p/sp_k1w/step
