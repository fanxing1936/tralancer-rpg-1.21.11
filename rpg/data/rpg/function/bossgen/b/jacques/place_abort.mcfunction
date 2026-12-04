scoreboard players set #st_jacques rpg_bg 0
scoreboard players set #h_jacques rpg_bg 0
kill @e[type=minecraft:marker,tag=rpg.bg.drop.jacques]
tellraw @s ["",{"text":"〖首领调度〗","color":"#C9A646","bold":true,"italic":false},{"text":"  三次均未找到合适平地，本次圣殿大团长雅克生成作废（未进入冷却）。","color":"#9C9A94","bold":false,"italic":false}]
