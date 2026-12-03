scoreboard players set #on rpg_bg_life 1
title @a[distance=..64] times 10 60 20
title @a[distance=..64] subtitle ["",{"text":"𝔗𝔥𝔢 𝔐𝔞𝔡 𝔎𝔦𝔫𝔤  ","color":"#8F7430","bold":false,"italic":false},{"text":"今天的课，从这里开始。","color":"#E6DFCF","bold":false,"italic":false}]
title @a[distance=..64] title ["",{"text":"疯人王 扫罗","color":"#FFFFFF","bold":true,"italic":false}]
tellraw @a[distance=..64] ["",{"text":"〖扫罗〗","color":"#D8DEE6","bold":true,"italic":false},{"text":" 𝔗𝔥𝔢 𝔐𝔞𝔡 𝔎𝔦𝔫𝔤","color":"#8F7430","bold":false,"italic":false},{"text":"  今天的课，从这里开始。","color":"#9C9A94","bold":false,"italic":false}]
playsound minecraft:entity.wither.spawn hostile @a[distance=..64] ~ ~ ~ 0.5 1.4
playsound minecraft:item.armor.equip_iron hostile @a[distance=..32] ~ ~ ~ 1 0.6
