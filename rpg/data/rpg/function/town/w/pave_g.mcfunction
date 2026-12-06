execute unless data storage rpg:town pv.G[0] run return 0
function rpg:town/w/pp_g with storage rpg:town pv.G[0]
data remove storage rpg:town pv.G[0]
scoreboard players remove #pb rpg_tw 1
execute if score #pb rpg_tw matches 1.. run function rpg:town/w/pave_g
