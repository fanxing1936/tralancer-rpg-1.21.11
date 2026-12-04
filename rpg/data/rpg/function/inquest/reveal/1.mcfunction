tag @s add rpg.name.1
scoreboard players set @s rpg_case1 3
title @s times 10 70 20
title @s title ["",{"text":"真　名　确　证","color":"#FFF2A8","bold":true,"italic":false}]
title @s subtitle ["",{"text":"弱点 · 傲慢无法承受自愿的低伏","color":"#5FD68C","bold":true,"italic":false}]
tellraw @s ["",{"text":"〖真名确证〗","color":"#C9A646","bold":true,"italic":false},{"text":" 𝔗𝔯𝔲𝔢 𝔑𝔞𝔪𝔢","color":"#8F7430","bold":false,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"text":"路西法","color":"#34975A","bold":false,"italic":false},{"text":"　弱点媒介：","color":"#9C9A94","italic":false},{"text":"谦卑之羽","color":"#E6DFCF","bold":true,"italic":false},{"text":"。","color":"#9C9A94","italic":false}]
playsound minecraft:block.beacon.activate player @s ~ ~ ~ 1 1.35
scoreboard players add @s rpg_ex_dxp 8
function rpg:inquest/give/page1
function rpg:guide/done/truename
