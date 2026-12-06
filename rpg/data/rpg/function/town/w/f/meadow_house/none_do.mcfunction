# 分 15 段，每刻一段（房子 marker 的 rpg_tw 分数记到第几段）
scoreboard players set #did rpg_tw 1
execute if score @s rpg_tw matches 0 run return run function rpg:town/w/f/meadow_house/none/p0
execute if score @s rpg_tw matches 1 run return run function rpg:town/w/f/meadow_house/none/p1
execute if score @s rpg_tw matches 2 run return run function rpg:town/w/f/meadow_house/none/p2
execute if score @s rpg_tw matches 3 run return run function rpg:town/w/f/meadow_house/none/p3
execute if score @s rpg_tw matches 4 run return run function rpg:town/w/f/meadow_house/none/p4
execute if score @s rpg_tw matches 5 run return run function rpg:town/w/f/meadow_house/none/p5
execute if score @s rpg_tw matches 6 run return run function rpg:town/w/f/meadow_house/none/p6
execute if score @s rpg_tw matches 7 run return run function rpg:town/w/f/meadow_house/none/p7
execute if score @s rpg_tw matches 8 run return run function rpg:town/w/f/meadow_house/none/p8
execute if score @s rpg_tw matches 9 run return run function rpg:town/w/f/meadow_house/none/p9
execute if score @s rpg_tw matches 10 run return run function rpg:town/w/f/meadow_house/none/p10
execute if score @s rpg_tw matches 11 run return run function rpg:town/w/f/meadow_house/none/p11
execute if score @s rpg_tw matches 12 run return run function rpg:town/w/f/meadow_house/none/p12
execute if score @s rpg_tw matches 13 run return run function rpg:town/w/f/meadow_house/none/p13
execute if score @s rpg_tw matches 14 run return run function rpg:town/w/f/meadow_house/none/p14
