particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.2 0.05 0.2 0 2
scoreboard players remove #mx_t rpg_art 1
execute unless block ~ ~ ~ #rpg:arts/pass run return 0
execute if score #mx_t rpg_art matches ..0 run return 0
execute positioned ^ ^ ^0.5 run function rpg:arts/p/ax_h1v/step
