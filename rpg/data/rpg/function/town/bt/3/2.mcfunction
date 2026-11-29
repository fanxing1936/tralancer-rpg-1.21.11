scoreboard players set #hm rpg_tw -999
execute positioned ~-85 0 ~-2 positioned over motion_blocking_no_leaves unless block ~ ~-1 ~ #rpg:town_clear run function rpg:town/s/max
execute positioned ~-29 0 ~-2 positioned over motion_blocking_no_leaves unless block ~ ~-1 ~ #rpg:town_clear run function rpg:town/s/max
execute positioned ~-85 0 ~36 positioned over motion_blocking_no_leaves unless block ~ ~-1 ~ #rpg:town_clear run function rpg:town/s/max
execute positioned ~-29 0 ~36 positioned over motion_blocking_no_leaves unless block ~ ~-1 ~ #rpg:town_clear run function rpg:town/s/max
execute positioned ~-57 0 ~17 positioned over motion_blocking_no_leaves unless block ~ ~-1 ~ #rpg:town_clear run function rpg:town/s/max
execute if score #hm rpg_tw matches -999 run scoreboard players operation #hm rpg_tw = #h0 rpg_tw
scoreboard players remove #hm rpg_tw 1
execute store result storage rpg:town m.y int 1 run scoreboard players get #hm rpg_tw
function rpg:town/t/3/2 with storage rpg:town m
