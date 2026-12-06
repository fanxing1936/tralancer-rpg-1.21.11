# 故乡还没激活好：黑幕里等（最多 60 秒），人先挪到镇中心上空，区块加载了镇就会激活
scoreboard players add @s rpg_tw_hw 1
execute if score @s rpg_tw_hw matches 60.. run return run function rpg:town/home/release
execute unless entity @s[tag=rpg.tw.wait] run gamemode spectator @s
tag @s add rpg.tw.wait
effect give @s minecraft:blindness infinite 0 true
execute if score #sv rpg_tw matches 2 run function rpg:town/home/above with storage rpg:town h
scoreboard players set @s rpg_hud_hold 40
title @s actionbar ["",{"text":"正在为你的故乡点亮灯火……","color":"#9C9A94","bold":false,"italic":false},{"text":"（最多等一分钟，之后先放你去走走）","color":"#797979","bold":false,"italic":false}]
