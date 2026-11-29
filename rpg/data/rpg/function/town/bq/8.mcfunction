# 放第 #bn 栋房子（positioned 镇中心 y=0；town/q 每刻一栋，放完跑 build/t8 收尾）
execute if score #bn rpg_tw matches 0 run return run function rpg:town/bt/8/0
execute if score #bn rpg_tw matches 1 run return run function rpg:town/bt/8/1
execute if score #bn rpg_tw matches 2 run return run function rpg:town/bt/8/2
execute if score #bn rpg_tw matches 3 run return run function rpg:town/bt/8/3
execute if score #bn rpg_tw matches 4 run return run function rpg:town/bt/8/4
execute if score #bn rpg_tw matches 5 run return run function rpg:town/bt/8/5
execute if score #bn rpg_tw matches 6 run return run function rpg:town/bt/8/6
execute if score #bn rpg_tw matches 7 run return run function rpg:town/bt/8/7
execute if score #bn rpg_tw matches 8 run return run function rpg:town/bt/8/8
execute if score #bn rpg_tw matches 9 run return run function rpg:town/bt/8/9
execute if score #bn rpg_tw matches 10 run return run function rpg:town/bt/8/10
execute if score #bn rpg_tw matches 11 run return run function rpg:town/bt/8/11
function rpg:town/build/t8 with storage rpg:town m
scoreboard players set #qs rpg_tw 3
