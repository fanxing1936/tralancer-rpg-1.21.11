tp @a[tag=rpg.art.me,limit=1] ~ ~ ~
particle minecraft:sweep_attack ~ ~1 ~ 0.1 0.2 0.1 0 1
execute as @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..1.3] at @s run function rpg:arts/p/sw_s1/hit
scoreboard players remove #r rpg_art 1
execute if score #r rpg_art matches 1.. run function rpg:arts/p/sw_s1/step
