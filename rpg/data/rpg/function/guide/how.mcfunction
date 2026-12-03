# 「怎么做？」（as 玩家）
function rpg:guide/next/pick
execute if score #k rpg_gd matches 0 run return run tellraw @s ["",{"text":"〖旅途〗","color":"#C9A646","bold":true,"italic":false},{"text":"  眼下没有要催你的事。按 L 看整张旅途。","color":"#9C9A94","bold":false,"italic":false}]
execute if score #k rpg_gd matches 1 run return run function rpg:guide/how/n1
execute if score #k rpg_gd matches 2 run return run function rpg:guide/how/n2
execute if score #k rpg_gd matches 3 run return run function rpg:guide/how/n3
execute if score #k rpg_gd matches 4 run return run function rpg:guide/how/n4
execute if score #k rpg_gd matches 5 run return run function rpg:guide/how/n5
execute if score #k rpg_gd matches 6 run return run function rpg:guide/how/n6
execute if score #k rpg_gd matches 7 run return run function rpg:guide/how/n7
execute if score #k rpg_gd matches 8 run return run function rpg:guide/how/n8
execute if score #k rpg_gd matches 9 run return run function rpg:guide/how/n9
execute if score #k rpg_gd matches 10 run return run function rpg:guide/how/n10
execute if score #k rpg_gd matches 11 run return run function rpg:guide/how/n11
execute if score #k rpg_gd matches 12 run return run function rpg:guide/how/n12
execute if score #k rpg_gd matches 13 run return run function rpg:guide/how/n13
execute if score #k rpg_gd matches 14 run return run function rpg:guide/how/n14
execute if score #k rpg_gd matches 15 run return run function rpg:guide/how/n15
execute if score #k rpg_gd matches 16 run return run function rpg:guide/how/n16
execute if score #k rpg_gd matches 17 run return run function rpg:guide/how/n17
execute if score #k rpg_gd matches 18 run return run function rpg:guide/how/n18
execute if score #k rpg_gd matches 19 run return run function rpg:guide/how/n19
execute if score #k rpg_gd matches 20 run return run function rpg:guide/how/n20
execute if score #k rpg_gd matches 21 run return run function rpg:guide/how/n21
execute if score #k rpg_gd matches 22 run return run function rpg:guide/how/n22
execute if score #k rpg_gd matches 23 run return run function rpg:guide/how/n23
execute if score #k rpg_gd matches 24 run return run function rpg:guide/how/n24
execute if score #k rpg_gd matches 25 run return run function rpg:guide/how/n25
