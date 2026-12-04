# 在这名玩家附近提前 10 秒落点预兆，再降下基路伯（add_bossgen.py）
kill @e[type=minecraft:marker,tag=rpg.pl.cm]
summon minecraft:marker ~ ~ ~ {Tags:["rpg.pl.cm"]}
spreadplayers ~ ~ 4 24 under 330 false @e[type=minecraft:marker,tag=rpg.pl.cm,limit=1]
execute at @e[type=minecraft:marker,tag=rpg.pl.cm,limit=1] run tellraw @a[distance=..64] ["",{"text":"〖失乐园〗","color":"#FFF2A8","bold":true,"italic":false},{"text":"  天穹降下火焰剑光柱——游荡的基路伯将在 10 秒后落地！","color":"#9C9A94","bold":false,"italic":false}]
execute at @e[type=minecraft:marker,tag=rpg.pl.cm,limit=1] run function rpg:bossgen/pl/cherub_warn_fx
schedule function rpg:bossgen/pl/cherub_land 200t
