scoreboard players set #hm rpg_tw -999
execute positioned ~-37 0 ~46 positioned over motion_blocking_no_leaves unless block ~ ~-1 ~ #rpg:town_clear run function rpg:town/s/max
execute positioned ~15 0 ~46 positioned over motion_blocking_no_leaves unless block ~ ~-1 ~ #rpg:town_clear run function rpg:town/s/max
execute positioned ~-37 0 ~76 positioned over motion_blocking_no_leaves unless block ~ ~-1 ~ #rpg:town_clear run function rpg:town/s/max
execute positioned ~15 0 ~76 positioned over motion_blocking_no_leaves unless block ~ ~-1 ~ #rpg:town_clear run function rpg:town/s/max
execute positioned ~-11 0 ~61 positioned over motion_blocking_no_leaves unless block ~ ~-1 ~ #rpg:town_clear run function rpg:town/s/max
execute if score #hm rpg_tw matches -999 run scoreboard players operation #hm rpg_tw = #h0 rpg_tw
scoreboard players remove #hm rpg_tw 1
execute store result storage rpg:town m.y int 1 run scoreboard players get #hm rpg_tw
function rpg:town/t/5/4 with storage rpg:town m
