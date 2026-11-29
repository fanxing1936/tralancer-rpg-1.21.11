# 削平队列的一条（positioned 镇中心、y = 地面上一格）：[I; x0 y0 z0 x1 y1 z1 种类]，从末尾取
execute unless data storage rpg:town q.f[0] run return 0
execute store result score #k rpg_tw run data get storage rpg:town q.f[-1][6]
execute store result storage rpg:town q.e.a int 1 run data get storage rpg:town q.f[-1][0]
execute store result storage rpg:town q.e.b int 1 run data get storage rpg:town q.f[-1][1]
execute store result storage rpg:town q.e.c int 1 run data get storage rpg:town q.f[-1][2]
execute store result storage rpg:town q.e.d int 1 run data get storage rpg:town q.f[-1][3]
execute store result storage rpg:town q.e.e int 1 run data get storage rpg:town q.f[-1][4]
execute store result storage rpg:town q.e.f int 1 run data get storage rpg:town q.f[-1][5]
execute if score #k rpg_tw matches 0 run function rpg:town/q/f0 with storage rpg:town q.e
execute if score #k rpg_tw matches 1 run function rpg:town/q/f1 with storage rpg:town q.e
execute if score #k rpg_tw matches 2 run function rpg:town/q/f2 with storage rpg:town q.e
execute if score #k rpg_tw matches 3 run function rpg:town/q/f3 with storage rpg:town q.e
execute if score #k rpg_tw matches 4 run function rpg:town/q/f4 with storage rpg:town q.e
execute if score #k rpg_tw matches 5 if score #var rpg_tw matches 1 run function rpg:town/q/f5 with storage rpg:town q.e
execute if score #k rpg_tw matches 6 if score #var rpg_tw matches 2 run function rpg:town/q/f6 with storage rpg:town q.e
execute store result score #vv rpg_tw run data get storage rpg:town q.f[-1][7]
execute if score #k rpg_tw matches 5 unless score #var rpg_tw matches 1 run scoreboard players set #vv rpg_tw 0
execute if score #k rpg_tw matches 6 unless score #var rpg_tw matches 2 run scoreboard players set #vv rpg_tw 0
scoreboard players operation #nv rpg_tw -= #vv rpg_tw
data remove storage rpg:town q.f[-1]
scoreboard players remove #n rpg_tw 1
execute if score #n rpg_tw matches 1.. if score #nv rpg_tw matches 1.. run function rpg:town/q/pad
