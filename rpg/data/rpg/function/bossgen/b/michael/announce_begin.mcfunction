scoreboard players set #st_michael rpg_bg 3
scoreboard players set #tm_michael rpg_bg 5
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.michael,limit=1] run tellraw @a[distance=..64] ["",{"text":"〖天使长〗","color":"#FFF2A8","bold":true,"italic":false},{"text":"  「在天上就有了争战。」","color":"#9C9A94","bold":false,"italic":false}]
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.michael,limit=1] run function rpg:bossgen/b/michael/announce_fx
