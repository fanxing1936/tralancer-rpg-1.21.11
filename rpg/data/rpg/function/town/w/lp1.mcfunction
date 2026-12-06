data modify storage rpg:town lc set from entity @s data.late[0]
data remove entity @s data.late[0]
function rpg:town/w/lp2 with storage rpg:town lc
scoreboard players remove #ln rpg_tw 1
execute if score #ln rpg_tw matches 1.. run function rpg:town/w/lp1
