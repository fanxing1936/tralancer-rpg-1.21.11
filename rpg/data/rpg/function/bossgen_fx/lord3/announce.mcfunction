scoreboard players set #on rpg_bg_life 1
title @a[distance=..64] times 10 60 20
title @a[distance=..64] subtitle ["",{"text":"𝔄𝔟𝔞𝔡𝔡𝔬𝔫  ","color":"#8F7430","bold":false,"italic":false},{"text":"「怠惰」从王座上醒来。","color":"#E6DFCF","bold":false,"italic":false}]
title @a[distance=..64] title ["",{"text":"亚巴顿","color":"#FFFFFF","bold":true,"italic":false}]
tellraw @a[distance=..64] ["",{"text":"〖亚巴顿〗","color":"#8C90A1","bold":true,"italic":false},{"text":" 𝔄𝔟𝔞𝔡𝔡𝔬𝔫","color":"#8F7430","bold":false,"italic":false},{"text":"  「怠惰」从王座上醒来。","color":"#9C9A94","bold":false,"italic":false}]
playsound minecraft:entity.wither.spawn hostile @a[distance=..64] ~ ~ ~ 0.5 1.4
particle minecraft:dust_color_transition{from_color:[0.65,0.69,0.79],to_color:[0.42,0.42,0.44],scale:1.6} ~ ~1 ~ 1 2 1 0 64
