scoreboard players set #on rpg_bg_life 1
title @a[distance=..64] times 10 60 20
title @a[distance=..64] subtitle ["",{"text":"𝔏𝔢𝔳𝔦𝔞𝔱𝔥𝔞𝔫  ","color":"#8F7430","bold":false,"italic":false},{"text":"「嫉妒」从王座上醒来。","color":"#E6DFCF","bold":false,"italic":false}]
title @a[distance=..64] title ["",{"text":"利维坦","color":"#FFFFFF","bold":true,"italic":false}]
tellraw @a[distance=..64] ["",{"text":"〖利维坦〗","color":"#387AB7","bold":true,"italic":false},{"text":" 𝔏𝔢𝔳𝔦𝔞𝔱𝔥𝔞𝔫","color":"#8F7430","bold":false,"italic":false},{"text":"  「嫉妒」从王座上醒来。","color":"#9C9A94","bold":false,"italic":false}]
playsound minecraft:entity.wither.spawn hostile @a[distance=..64] ~ ~ ~ 0.5 1.4
particle minecraft:dust_color_transition{from_color:[0.31,0.62,0.94],to_color:[0.11,0.31,0.45],scale:1.6} ~ ~1 ~ 1 2 1 0 64
