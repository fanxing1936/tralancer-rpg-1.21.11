# 放第 #bn 栋房子（positioned 镇中心 y=0；town/q 每刻一栋，放完跑 build/t24 收尾）
data modify storage rpg:town m.sfx set value ""
execute if score #bn rpg_tw matches 0 run return run function rpg:town/bt/24/0
function rpg:town/build/t24 with storage rpg:town m
scoreboard players set #qs rpg_tw 3
