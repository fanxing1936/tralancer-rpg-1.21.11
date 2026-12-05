# 进过场：锚点 200 格内的玩家记下位置与模式，切旁观、附身机位
function rpg:lufinal/sub/clear
scoreboard players set #ct rpg_lufinal 0
kill @e[type=minecraft:item_display,tag=rpg.luf.cam]
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run summon minecraft:item_display ~ ~30 ~ {Tags:["rpg.luf.cam"],teleport_duration:0}
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tag @a[distance=..200,gamemode=!spectator] add rpg.luf.cutnew
tag @a[tag=rpg.luf.cut] remove rpg.luf.cutnew
execute as @a[tag=rpg.luf.cutnew] at @s run function rpg:lufinal/cut/enter_one
execute as @a[tag=rpg.luf.cut] run spectate @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] @s
scoreboard objectives add rpg_luf_skip trigger
scoreboard players set #skipv rpg_lufinal 0
