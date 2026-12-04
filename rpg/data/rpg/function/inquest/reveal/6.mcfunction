tag @s add rpg.name.6
scoreboard players set @s rpg_case6 3
title @s times 10 70 20
title @s title ["",{"text":"真　名　确　证","color":"#FFF2A8","bold":true,"italic":false}]
title @s subtitle ["",{"text":"弱点 · 色欲惧怕不被幻象改写的映照","color":"#D97AD9","bold":true,"italic":false}]
tellraw @s ["",{"text":"〖真名确证〗","color":"#C9A646","bold":true,"italic":false},{"text":" 𝔗𝔯𝔲𝔢 𝔑𝔞𝔪𝔢","color":"#8F7430","bold":false,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"text":"贝利尔","color":"#A057A9","bold":false,"italic":false},{"text":"　弱点媒介：","color":"#9C9A94","italic":false},{"text":"清醒之镜","color":"#E6DFCF","bold":true,"italic":false},{"text":"。","color":"#9C9A94","italic":false}]
playsound minecraft:block.beacon.activate player @s ~ ~ ~ 1 1.35
scoreboard players add @s rpg_ex_dxp 8
function rpg:inquest/give/page6
function rpg:guide/done/truename
