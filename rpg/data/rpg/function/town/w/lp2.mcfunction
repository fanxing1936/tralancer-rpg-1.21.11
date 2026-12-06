$execute positioned ~$(x) 0 ~$(z) unless loaded ~ ~ ~ run return run data modify entity @s data.late append value {x:$(x),z:$(z),k:"$(k)"}
$execute if data storage rpg:town {lc:{k:"P"}} positioned ~$(x) 0 ~$(z) positioned over motion_blocking_no_leaves run function rpg:town/w/p/p
$execute if data storage rpg:town {lc:{k:"C"}} positioned ~$(x) 0 ~$(z) positioned over motion_blocking_no_leaves run function rpg:town/w/p/c
$execute if data storage rpg:town {lc:{k:"G"}} positioned ~$(x) 0 ~$(z) positioned over motion_blocking_no_leaves run function rpg:town/w/p/g
$execute if data storage rpg:town {lc:{k:"M"}} positioned ~$(x) 0 ~$(z) positioned over motion_blocking_no_leaves run function rpg:town/w/p/m
