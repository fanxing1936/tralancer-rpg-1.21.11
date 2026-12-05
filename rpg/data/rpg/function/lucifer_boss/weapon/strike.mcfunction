# 判断目标身上是否已有未过期的虚空裂印（4 秒 = 80 刻）
scoreboard players add @s rpg_lub_vm 0
scoreboard players operation #age rpg_lub = #now rpg_lub
scoreboard players operation #age rpg_lub -= @s rpg_lub_vm
execute if score @s rpg_lub_vm matches 1.. if score #age rpg_lub matches 1..80 run return run function rpg:lucifer_boss/weapon/burst
# 种下新的虚空裂印（记录当前 gametime）
scoreboard players operation @s rpg_lub_vm = #now rpg_lub
tag @s add rpg.lub.be_mark
