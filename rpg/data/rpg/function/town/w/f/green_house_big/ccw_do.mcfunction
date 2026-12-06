# 分 13 段，每刻一段（房子 marker 的 rpg_tw 分数记到第几段）
scoreboard players set #did rpg_tw 1
execute if score @s rpg_tw matches 0 run return run function rpg:town/w/f/green_house_big/ccw/p0
execute if score @s rpg_tw matches 1 run return run function rpg:town/w/f/green_house_big/ccw/p1
execute if score @s rpg_tw matches 2 run return run function rpg:town/w/f/green_house_big/ccw/p2
execute if score @s rpg_tw matches 3 run return run function rpg:town/w/f/green_house_big/ccw/p3
execute if score @s rpg_tw matches 4 run return run function rpg:town/w/f/green_house_big/ccw/p4
execute if score @s rpg_tw matches 5 run return run function rpg:town/w/f/green_house_big/ccw/p5
execute if score @s rpg_tw matches 6 run return run function rpg:town/w/f/green_house_big/ccw/p6
execute if score @s rpg_tw matches 7 run return run function rpg:town/w/f/green_house_big/ccw/p7
execute if score @s rpg_tw matches 8 run return run function rpg:town/w/f/green_house_big/ccw/p8
execute if score @s rpg_tw matches 9 run return run function rpg:town/w/f/green_house_big/ccw/p9
execute if score @s rpg_tw matches 10 run return run function rpg:town/w/f/green_house_big/ccw/p10
execute if score @s rpg_tw matches 11 run return run function rpg:town/w/f/green_house_big/ccw/p11
execute if score @s rpg_tw matches 12 run return run function rpg:town/w/f/green_house_big/ccw/p12
