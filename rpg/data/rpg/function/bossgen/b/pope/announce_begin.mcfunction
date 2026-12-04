scoreboard players set #st_pope rpg_bg 3
scoreboard players set #tm_pope rpg_bg 5
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.pope,limit=1] run tellraw @a ["",{"text":"〖教廷〗","color":"#FFD85A","bold":true,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"selector":"@s","color":"#E6DFCF","bold":true,"italic":false},{"text":"被传唤至圣座前。","color":"#9C9A94","bold":false,"italic":false}]
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.pope,limit=1] run function rpg:bossgen/b/pope/announce_fx
