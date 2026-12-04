scoreboard players set #st_usurper rpg_bg 3
scoreboard players set #tm_usurper rpg_bg 5
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.usurper,limit=1] run tellraw @a[distance=..64] ["",{"text":"〖篡夺者〗","color":"#D596F2","bold":true,"italic":false},{"text":"  「这把椅子没有人坐。」","color":"#9C9A94","bold":false,"italic":false}]
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.usurper,limit=1] run function rpg:bossgen/b/usurper/announce_fx
