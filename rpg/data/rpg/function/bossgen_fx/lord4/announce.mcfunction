scoreboard players set #on rpg_bg_life 1
title @a[distance=..64] times 10 60 20
title @a[distance=..64] subtitle ["",{"text":"𝔅𝔢𝔢𝔩𝔷𝔢𝔟𝔲𝔟  ","color":"#8F7430","bold":false,"italic":false},{"text":"「暴食」从王座上醒来。","color":"#E6DFCF","bold":false,"italic":false}]
title @a[distance=..64] title ["",{"text":"别西卜","color":"#FFFFFF","bold":true,"italic":false}]
tellraw @a[distance=..64] ["",{"text":"〖别西卜〗","color":"#8CA83D","bold":true,"italic":false},{"text":" 𝔅𝔢𝔢𝔩𝔷𝔢𝔟𝔲𝔟","color":"#8F7430","bold":false,"italic":false},{"text":"  「暴食」从王座上醒来。","color":"#9C9A94","bold":false,"italic":false}]
playsound minecraft:entity.wither.spawn hostile @a[distance=..64] ~ ~ ~ 0.5 1.4
particle minecraft:dust_color_transition{from_color:[0.71,0.85,0.34],to_color:[0.35,0.42,0.12],scale:1.6} ~ ~1 ~ 1 2 1 0 64
