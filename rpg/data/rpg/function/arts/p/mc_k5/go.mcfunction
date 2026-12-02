scoreboard players set #r rpg_art 12
scoreboard players set #stop rpg_art 0
execute positioned ~ ~0.4 ~ positioned ^ ^ ^0.6 run function rpg:arts/p/mc_k5/step
tag @e[tag=rpg.art.hit] remove rpg.art.hit
