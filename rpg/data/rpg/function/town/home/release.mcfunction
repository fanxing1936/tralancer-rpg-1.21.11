# 等太久了：先放人（as 玩家）。回到第一次进服的地方；没有记录就原地缓降
scoreboard players reset @s rpg_tw_hw
tag @s remove rpg.tw.wait
tag @s add rpg.tw.pend
effect clear @s minecraft:blindness
gamemode survival @s
execute if score @s rpg_tw_gm matches 1 run gamemode creative @s
execute if score @s rpg_tw_gm matches 2 run gamemode adventure @s
effect give @s minecraft:slow_falling 30 0 true
execute store result storage rpg:onboard tmp.id int 1 run scoreboard players get @s rpg_fg_id
function rpg:onboard/back with storage rpg:onboard tmp
tellraw @s ["",{"text":"〖故乡〗","color":"#C9A646","bold":true,"italic":false},{"text":"  你的故乡还在找一块平地，一时半会儿建不好。先四处走走吧——建好了会告诉你，复活点会挪过去，再送你一卷余烬归途。","color":"#9C9A94","bold":false,"italic":false}]
