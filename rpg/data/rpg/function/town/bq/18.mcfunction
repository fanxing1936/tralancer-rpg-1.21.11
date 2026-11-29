# 放第 #bn 栋房子（positioned 镇中心 y=0；town/q 每刻一栋，放完跑 build/t18 收尾）
execute if score #bn rpg_tw matches 0 run return run function rpg:town/bt/18/0
execute if score #bn rpg_tw matches 1 run return run function rpg:town/bt/18/1
execute if score #bn rpg_tw matches 2 run return run function rpg:town/bt/18/2
execute if score #bn rpg_tw matches 3 run return run function rpg:town/bt/18/3
execute if score #bn rpg_tw matches 4 run return run function rpg:town/bt/18/4
execute if score #bn rpg_tw matches 5 run return run function rpg:town/bt/18/5
execute if score #bn rpg_tw matches 6 run return run function rpg:town/bt/18/6
execute if score #bn rpg_tw matches 7 run return run function rpg:town/bt/18/7
execute if score #bn rpg_tw matches 8 run return run function rpg:town/bt/18/8
execute if score #bn rpg_tw matches 9 run return run function rpg:town/bt/18/9
execute if score #bn rpg_tw matches 10 run return run function rpg:town/bt/18/10
execute if score #bn rpg_tw matches 11 run return run function rpg:town/bt/18/11
function rpg:town/build/t18 with storage rpg:town m
scoreboard players set #qs rpg_tw 3
