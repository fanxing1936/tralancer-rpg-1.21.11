# 每环多于 10 座：每刻去掉最挤的一座
execute if score #n0 rpg_tw matches 11.. run return run function rpg:town/w/sv/cull {r:0}
execute if score #n1 rpg_tw matches 11.. run return run function rpg:town/w/sv/cull {r:1}
function rpg:town/w/sv/assign
