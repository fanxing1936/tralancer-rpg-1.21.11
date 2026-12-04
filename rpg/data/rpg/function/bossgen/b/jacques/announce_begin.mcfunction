scoreboard players set #st_jacques rpg_bg 3
scoreboard players set #tm_jacques rpg_bg 5
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.jacques,limit=1] run tellraw @a[distance=..64] ["",{"text":"〖圣殿〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  以圣殿之誓，审判此人。","color":"#9C9A94","bold":false,"italic":false}]
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.jacques,limit=1] run function rpg:bossgen/b/jacques/announce_fx
