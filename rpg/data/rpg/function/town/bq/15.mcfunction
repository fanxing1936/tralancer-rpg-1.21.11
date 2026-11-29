# 放第 #bn 栋房子（positioned 镇中心 y=0；town/q 每刻一栋，放完跑 build/t15 收尾）
execute if score #bn rpg_tw matches 0 run return run function rpg:town/bt/15/0
execute if score #bn rpg_tw matches 1 run return run function rpg:town/bt/15/1
execute if score #bn rpg_tw matches 2 run return run function rpg:town/bt/15/2
execute if score #bn rpg_tw matches 3 run return run function rpg:town/bt/15/3
execute if score #bn rpg_tw matches 4 run return run function rpg:town/bt/15/4
execute if score #bn rpg_tw matches 5 run return run function rpg:town/bt/15/5
execute if score #bn rpg_tw matches 6 run return run function rpg:town/bt/15/6
execute if score #bn rpg_tw matches 7 run return run function rpg:town/bt/15/7
execute if score #bn rpg_tw matches 8 run return run function rpg:town/bt/15/8
execute if score #bn rpg_tw matches 9 run return run function rpg:town/bt/15/9
execute if score #bn rpg_tw matches 10 run return run function rpg:town/bt/15/10
execute if score #bn rpg_tw matches 11 run return run function rpg:town/bt/15/11
execute if score #bn rpg_tw matches 12 run return run function rpg:town/bt/15/12
function rpg:town/build/t15 with storage rpg:town m
scoreboard players set #qs rpg_tw 3
