# 故乡还在建：先在黑幕里等（最多 60 秒）
scoreboard players add @s rpg_tw_hw 1
execute if score @s rpg_tw_hw matches 60.. run return run function rpg:town/home/release
execute unless entity @s[tag=rpg.tw.wait] run gamemode spectator @s
tag @s add rpg.tw.wait
effect give @s minecraft:blindness infinite 0 true
title @s actionbar ["",{"text":"正在为你的故乡清出一块平地……","color":"#9C9A94","bold":false,"italic":false},{"text":"（最多等一分钟，之后先放你去走走）","color":"#797979","bold":false,"italic":false}]
