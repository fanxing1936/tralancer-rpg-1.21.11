scoreboard players set #st_saul rpg_bg 3
scoreboard players set #tm_saul rpg_bg 5
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.saul,limit=1] run tellraw @a[distance=..64] ["",{"text":"〖扫罗〗","color":"#E6DFCF","bold":true,"italic":false},{"text":"  焦土上的风声停住了——旧元帅拔出了剑。","color":"#9C9A94","bold":false,"italic":false}]
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.saul,limit=1] run function rpg:bossgen/b/saul/announce_fx
