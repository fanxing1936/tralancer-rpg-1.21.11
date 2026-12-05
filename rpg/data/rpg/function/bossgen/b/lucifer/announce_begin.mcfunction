scoreboard players set #st_lucifer rpg_bg 3
scoreboard players set #tm_lucifer rpg_bg 5
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.lucifer,limit=1] run tellraw @a ["",{"text":"〖撒旦出坑〗","color":"#5FD68C","bold":true,"italic":false},{"text":"  无底坑深处传来了晨星的回响。","color":"#9C9A94","bold":false,"italic":false}]
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.lucifer,limit=1] run function rpg:bossgen/b/lucifer/announce_fx
