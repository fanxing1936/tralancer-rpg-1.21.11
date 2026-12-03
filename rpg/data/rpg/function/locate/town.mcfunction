scoreboard objectives add rpg_loc dummy
execute unless dimension minecraft:overworld run return run tellraw @s ["",{"text":"〖查找〗","color":"#C9A646","bold":true,"italic":false},{"text":"  城镇、地标和林中营地都在主世界；回主世界再查。","color":"#9C9A94","bold":false,"italic":false}]
execute store result score #px rpg_loc run data get entity @s Pos[0]
execute store result score #pz rpg_loc run data get entity @s Pos[2]
scoreboard players set #best rpg_loc 2147483647
scoreboard players set #bi rpg_loc 0
scoreboard players set #mode rpg_loc 1
execute if score #s1 rpg_tw matches 3 run function rpg:locate/t/d1
execute if score #s2 rpg_tw matches 3 run function rpg:locate/t/d2
execute if score #s3 rpg_tw matches 3 run function rpg:locate/t/d3
execute if score #s4 rpg_tw matches 3 run function rpg:locate/t/d4
execute if score #s5 rpg_tw matches 3 run function rpg:locate/t/d5
execute if score #s6 rpg_tw matches 3 run function rpg:locate/t/d6
execute if score #s7 rpg_tw matches 3 run function rpg:locate/t/d7
execute if score #s8 rpg_tw matches 3 run function rpg:locate/t/d8
execute if score #s9 rpg_tw matches 3 run function rpg:locate/t/d9
execute if score #s10 rpg_tw matches 3 run function rpg:locate/t/d10
execute if score #s11 rpg_tw matches 3 run function rpg:locate/t/d11
execute if score #s12 rpg_tw matches 3 run function rpg:locate/t/d12
execute if score #s13 rpg_tw matches 3 run function rpg:locate/t/d13
execute if score #s14 rpg_tw matches 3 run function rpg:locate/t/d14
execute if score #s15 rpg_tw matches 3 run function rpg:locate/t/d15
execute if score #s16 rpg_tw matches 3 run function rpg:locate/t/d16
execute if score #s17 rpg_tw matches 3 run function rpg:locate/t/d17
execute if score #s18 rpg_tw matches 3 run function rpg:locate/t/d18
execute if score #s19 rpg_tw matches 3 run function rpg:locate/t/d19
execute if score #s20 rpg_tw matches 3 run function rpg:locate/t/d20
execute if score #s21 rpg_tw matches 3 run function rpg:locate/t/d21
execute if score #s22 rpg_tw matches 3 run function rpg:locate/t/d22
execute if score #s23 rpg_tw matches 3 run function rpg:locate/t/d23
execute if score #s24 rpg_tw matches 3 run function rpg:locate/t/d24
execute if score #bi rpg_loc matches 0 run return run tellraw @s ["",{"text":"〖查找〗","color":"#C9A646","bold":true,"italic":false},{"text":"  还没有建好的城镇或地标。城镇在有人走近时才选址建造，管理员可以用 rpg:town/admin/prebuild 一次排完。","color":"#9C9A94","bold":false,"italic":false}]
tellraw @s ["",{"text":"〖查找〗","color":"#C9A646","bold":true,"italic":false},{"text":"  离你最近的：","color":"#9C9A94","bold":false,"italic":false}]
execute if score #bi rpg_loc matches 1 run function rpg:locate/t/show1
execute if score #bi rpg_loc matches 2 run function rpg:locate/t/show2
execute if score #bi rpg_loc matches 3 run function rpg:locate/t/show3
execute if score #bi rpg_loc matches 4 run function rpg:locate/t/show4
execute if score #bi rpg_loc matches 5 run function rpg:locate/t/show5
execute if score #bi rpg_loc matches 6 run function rpg:locate/t/show6
execute if score #bi rpg_loc matches 7 run function rpg:locate/t/show7
execute if score #bi rpg_loc matches 8 run function rpg:locate/t/show8
execute if score #bi rpg_loc matches 9 run function rpg:locate/t/show9
execute if score #bi rpg_loc matches 10 run function rpg:locate/t/show10
execute if score #bi rpg_loc matches 11 run function rpg:locate/t/show11
execute if score #bi rpg_loc matches 12 run function rpg:locate/t/show12
execute if score #bi rpg_loc matches 13 run function rpg:locate/t/show13
execute if score #bi rpg_loc matches 14 run function rpg:locate/t/show14
execute if score #bi rpg_loc matches 15 run function rpg:locate/t/show15
execute if score #bi rpg_loc matches 16 run function rpg:locate/t/show16
execute if score #bi rpg_loc matches 17 run function rpg:locate/t/show17
execute if score #bi rpg_loc matches 18 run function rpg:locate/t/show18
execute if score #bi rpg_loc matches 19 run function rpg:locate/t/show19
execute if score #bi rpg_loc matches 20 run function rpg:locate/t/show20
execute if score #bi rpg_loc matches 21 run function rpg:locate/t/show21
execute if score #bi rpg_loc matches 22 run function rpg:locate/t/show22
execute if score #bi rpg_loc matches 23 run function rpg:locate/t/show23
execute if score #bi rpg_loc matches 24 run function rpg:locate/t/show24
