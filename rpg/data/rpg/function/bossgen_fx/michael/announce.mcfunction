scoreboard players set #on rpg_bg_life 1
title @a[distance=..64] times 10 60 20
title @a[distance=..64] subtitle ["",{"text":"𝔔𝔲𝔦𝔰 𝔲𝔱 𝔇𝔢𝔲𝔰  ","color":"#8F7430","bold":false,"italic":false},{"text":"在天上就有了争战。","color":"#E6DFCF","bold":false,"italic":false}]
title @a[distance=..64] title ["",{"text":"天使长 米迦勒","color":"#FFF5EE","bold":true,"italic":false}]
tellraw @a[distance=..64] ["",{"text":"〖天使长〗","color":"#FF805F","bold":true,"italic":false},{"text":" 𝔔𝔲𝔦𝔰 𝔲𝔱 𝔇𝔢𝔲𝔰","color":"#8F7430","bold":false,"italic":false},{"text":"  在天上就有了争战。","color":"#9C9A94","bold":false,"italic":false}]
playsound minecraft:entity.wither.spawn hostile @a[distance=..64] ~ ~ ~ 0.5 1.4
summon minecraft:text_display ~ ~22 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#FFFFFF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:8f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[30f,30f,30f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 80
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 19
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
summon minecraft:text_display ~ ~22 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#FFFFFF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:8f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[17.5f,17.5f,17.5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 12
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 22
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
summon minecraft:text_display ~ ~30 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#FFFFFF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:8f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[10f,10f,10f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 60
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 20
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
playsound minecraft:item.trident.thunder hostile @a[distance=..96] ~ ~ ~ 1.5 1.4
