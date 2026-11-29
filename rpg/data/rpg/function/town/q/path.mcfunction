# 土径队列的一格（positioned 镇中心 y=0）：[I; x z 种类]，从末尾取
execute unless data storage rpg:town q.p[0] run return 0
execute store result score #k rpg_tw run data get storage rpg:town q.p[-1][2]
execute store result storage rpg:town q.e.x int 1 run data get storage rpg:town q.p[-1][0]
execute store result storage rpg:town q.e.z int 1 run data get storage rpg:town q.p[-1][1]
execute if score #k rpg_tw matches 0 run function rpg:town/q/p0 with storage rpg:town q.e
execute if score #k rpg_tw matches 1 run function rpg:town/q/p1 with storage rpg:town q.e
execute if score #k rpg_tw matches 2 run function rpg:town/q/p2 with storage rpg:town q.e
execute if score #k rpg_tw matches 3 run function rpg:town/q/p3 with storage rpg:town q.e
data remove storage rpg:town q.p[-1]
scoreboard players remove #n rpg_tw 1
execute if score #n rpg_tw matches 1.. run function rpg:town/q/path
