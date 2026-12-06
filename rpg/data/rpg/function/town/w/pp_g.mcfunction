# 一格土径（as/at 镇中心）；那格的区块没加载就记到镇中心 marker 的 data.late，以后每秒再试
$execute positioned ~$(x) 0 ~$(z) unless loaded ~ ~ ~ run return run data modify entity @s data.late append value {x:$(x),z:$(z),k:"G"}
$execute positioned ~$(x) 0 ~$(z) positioned over motion_blocking_no_leaves run function rpg:town/w/p/g
