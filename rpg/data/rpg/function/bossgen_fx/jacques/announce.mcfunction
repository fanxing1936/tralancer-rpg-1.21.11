scoreboard players set #on rpg_bg_life 1
title @a[distance=..64] times 10 60 20
title @a[distance=..64] subtitle ["",{"text":"𝔗𝔥𝔢 𝔅𝔲𝔯𝔫𝔦𝔫𝔤 𝔒𝔞𝔱𝔥  ","color":"#8F7430","bold":false,"italic":false},{"text":"以圣殿之誓，审判此人。","color":"#E6DFCF","bold":false,"italic":false}]
title @a[distance=..64] title ["",{"text":"圣殿大团长 雅克","color":"#FF8A3D","bold":true,"italic":false}]
tellraw @a[distance=..64] ["",{"text":"〖雅克〗","color":"#C04A3C","bold":true,"italic":false},{"text":" 𝔗𝔥𝔢 𝔅𝔲𝔯𝔫𝔦𝔫𝔤 𝔒𝔞𝔱𝔥","color":"#8F7430","bold":false,"italic":false},{"text":"  以圣殿之誓，审判此人。","color":"#9C9A94","bold":false,"italic":false}]
playsound minecraft:entity.wither.spawn hostile @a[distance=..64] ~ ~ ~ 0.5 1.4
playsound minecraft:item.goat_horn.sound.1 hostile @a[distance=..64] ~ ~ ~ 2 0.5
summon minecraft:item_display ~ ~0.04 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/glow","minecraft:custom_model_data":{colors:[5902854]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[22f,1f,22f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 24
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 16
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
