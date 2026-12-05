scoreboard players set #on rpg_luf_life 1
# 捡起金苹果（as/at 玩家）：一闪紫，收掉最近的苹果
kill @e[tag=rpg.luf.apple,distance=..4]
particle minecraft:dust{color:[0.66,0.55,1.00],scale:1.6} ~ ~1 ~ 0.6 0.9 0.6 0 40 force @s
particle minecraft:reverse_portal ~ ~1 ~ 0.5 0.8 0.5 0.1 40
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 1 0.5
playsound minecraft:block.beacon.power_select player @s ~ ~ ~ 1 1.6
title @s times 0 6 10
title @s subtitle ["",{"text":"✦","color":"#A98BFF","bold":true,"italic":false}]
title @s title ""
