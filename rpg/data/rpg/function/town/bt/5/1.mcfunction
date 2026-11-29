scoreboard players set #hm rpg_tw -999
execute positioned ~-33 0 ~-95 positioned over motion_blocking_no_leaves unless block ~ ~-1 ~ #rpg:town_clear run function rpg:town/s/max
execute positioned ~9 0 ~-95 positioned over motion_blocking_no_leaves unless block ~ ~-1 ~ #rpg:town_clear run function rpg:town/s/max
execute positioned ~-33 0 ~-27 positioned over motion_blocking_no_leaves unless block ~ ~-1 ~ #rpg:town_clear run function rpg:town/s/max
execute positioned ~9 0 ~-27 positioned over motion_blocking_no_leaves unless block ~ ~-1 ~ #rpg:town_clear run function rpg:town/s/max
execute positioned ~-12 0 ~-61 positioned over motion_blocking_no_leaves unless block ~ ~-1 ~ #rpg:town_clear run function rpg:town/s/max
execute if score #hm rpg_tw matches -999 run scoreboard players operation #hm rpg_tw = #h0 rpg_tw
scoreboard players remove #hm rpg_tw 1
execute store result storage rpg:town m.y int 1 run scoreboard players get #hm rpg_tw
function rpg:town/t/5/1 with storage rpg:town m
