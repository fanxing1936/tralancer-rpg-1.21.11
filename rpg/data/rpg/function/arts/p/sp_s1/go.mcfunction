scoreboard players set #r rpg_art 10
scoreboard players set #stop rpg_art 0
execute positioned ~ ~1.5 ~ positioned ^ ^ ^0.6 run function rpg:arts/p/sp_s1/step
tag @e[tag=rpg.art.hit] remove rpg.art.hit
