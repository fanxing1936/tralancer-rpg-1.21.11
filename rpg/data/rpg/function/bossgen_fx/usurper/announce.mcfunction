scoreboard players set #on rpg_bg_life 1
title @a[distance=..64] times 10 60 20
title @a[distance=..64] subtitle ["",{"text":"𝔘𝔰𝔲𝔯𝔭𝔞𝔱𝔬𝔯  ","color":"#8F7430","bold":false,"italic":false},{"text":"这把椅子没有人坐。","color":"#E6DFCF","bold":false,"italic":false}]
title @a[distance=..64] title ["",{"text":"篡夺者 达里奥·所罗门","color":"#E8F4FF","bold":true,"italic":false}]
tellraw @a[distance=..64] ["",{"text":"〖篡夺者〗","color":"#B784D6","bold":true,"italic":false},{"text":" 𝔘𝔰𝔲𝔯𝔭𝔞𝔱𝔬𝔯","color":"#8F7430","bold":false,"italic":false},{"text":"  这把椅子没有人坐。","color":"#9C9A94","bold":false,"italic":false}]
playsound minecraft:entity.wither.spawn hostile @a[distance=..64] ~ ~ ~ 0.5 1.4
summon minecraft:text_display ~ ~ ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#62D9E8"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,2.1f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,0.01f,2f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 60
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 9
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
