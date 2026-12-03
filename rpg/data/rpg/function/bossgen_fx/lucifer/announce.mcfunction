scoreboard players set #on rpg_bg_life 1
title @a times 10 60 20
title @a subtitle ["",{"text":"𝔏𝔲𝔠𝔦𝔣𝔢𝔯  ","color":"#8F7430","bold":false,"italic":false},{"text":"无底坑打开了。","color":"#E6DFCF","bold":false,"italic":false}]
title @a title ["",{"text":"撒　旦","color":"#FFFFFF","bold":true,"italic":false}]
tellraw @a ["",{"text":"〖撒旦出坑〗","color":"#C04A3C","bold":true,"italic":false},{"text":" 𝔈𝔵 𝔄𝔟𝔶𝔰𝔰𝔬","color":"#8F7430","bold":false,"italic":false},{"text":"  无底坑打开了。七宗罪的王座重新点燃。","color":"#9C9A94","bold":false,"italic":false}]
playsound minecraft:entity.ender_dragon.growl hostile @a[distance=..96] ~ ~ ~ 2 0.5
summon minecraft:item_display ~ ~0.06 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/glow","minecraft:custom_model_data":{colors:[12601916]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[30f,1f,30f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 30
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 17
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
