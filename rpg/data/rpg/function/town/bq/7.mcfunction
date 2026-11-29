# 放第 #bn 栋房子（positioned 镇中心 y=0；town/q 每刻一栋，放完跑 build/t7 收尾）
execute if score #bn rpg_tw matches 0 run return run function rpg:town/bt/7/0
execute if score #bn rpg_tw matches 1 run return run function rpg:town/bt/7/1
execute if score #bn rpg_tw matches 2 run return run function rpg:town/bt/7/2
execute if score #bn rpg_tw matches 3 run return run function rpg:town/bt/7/3
execute if score #bn rpg_tw matches 4 run return run function rpg:town/bt/7/4
execute if score #bn rpg_tw matches 5 run return run function rpg:town/bt/7/5
execute if score #bn rpg_tw matches 6 run return run function rpg:town/bt/7/6
execute if score #bn rpg_tw matches 7 run return run function rpg:town/bt/7/7
execute if score #bn rpg_tw matches 8 run return run function rpg:town/bt/7/8
execute if score #bn rpg_tw matches 9 run return run function rpg:town/bt/7/9
execute if score #bn rpg_tw matches 10 run return run function rpg:town/bt/7/10
execute if score #bn rpg_tw matches 11 run return run function rpg:town/bt/7/11
function rpg:town/build/t7 with storage rpg:town m
scoreboard players set #qs rpg_tw 3
