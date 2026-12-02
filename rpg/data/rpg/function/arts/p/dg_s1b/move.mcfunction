tp @a[tag=rpg.art.me,limit=1] ~ ~ ~
particle minecraft:large_smoke ~ ~1 ~ 0.1 0.2 0.1 0 1
scoreboard players remove #r rpg_art 1
execute if score #r rpg_art matches 1.. run function rpg:arts/p/dg_s1b/step
