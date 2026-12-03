scoreboard players set #on rpg_bg_life 1
title @a[distance=..64] times 10 60 20
title @a[distance=..64] subtitle ["",{"text":"𝔖𝔞𝔪𝔞𝔢𝔩  ","color":"#8F7430","bold":false,"italic":false},{"text":"「暴怒」从王座上醒来。","color":"#E6DFCF","bold":false,"italic":false}]
title @a[distance=..64] title ["",{"text":"萨麦尔","color":"#FFFFFF","bold":true,"italic":false}]
tellraw @a[distance=..64] ["",{"text":"〖萨麦尔〗","color":"#C4433A","bold":true,"italic":false},{"text":" 𝔖𝔞𝔪𝔞𝔢𝔩","color":"#8F7430","bold":false,"italic":false},{"text":"  「暴怒」从王座上醒来。","color":"#9C9A94","bold":false,"italic":false}]
playsound minecraft:entity.wither.spawn hostile @a[distance=..64] ~ ~ ~ 0.5 1.4
particle minecraft:dust_color_transition{from_color:[1.0,0.36,0.32],to_color:[0.48,0.14,0.11],scale:1.6} ~ ~1 ~ 1 2 1 0 64
