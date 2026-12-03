scoreboard players set #on rpg_bg_life 1
title @a times 10 60 20
title @a subtitle ["",{"text":"𝔖𝔞𝔫𝔠𝔱𝔞 𝔖𝔢𝔡𝔢𝔰  ","color":"#8F7430","bold":false,"italic":false},{"text":"你被传唤至圣座之前。","color":"#E6DFCF","bold":false,"italic":false}]
title @a title ["",{"text":"教　皇","color":"#FFF2A8","bold":true,"italic":false}]
execute if data storage rpg:bossgen fx{via:"item"} run tellraw @a ["",{"text":"〖教廷〗","color":"#C9A646","bold":true,"italic":false},{"text":" 𝔄𝔫𝔞𝔱𝔥𝔢𝔪𝔞","color":"#8F7430","bold":false,"italic":false},{"text":"  异端宣告：此人当受审判。","color":"#9C9A94","bold":false,"italic":false}]
execute unless data storage rpg:bossgen fx{via:"item"} run tellraw @a ["",{"text":"〖教廷〗","color":"#C9A646","bold":true,"italic":false},{"text":" 𝔄𝔲𝔡𝔦𝔢𝔫𝔱𝔦𝔞","color":"#8F7430","bold":false,"italic":false},{"text":"  七柱已结案。圣座接见你。","color":"#9C9A94","bold":false,"italic":false}]
playsound minecraft:block.bell.use hostile @a[distance=..96] ~ ~ ~ 3 0.4
summon minecraft:text_display ~ ~ ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#FFD85A"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,2.1f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,0.01f,2f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 60
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 9
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
summon minecraft:item_display ~ ~0.07 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/sigil","minecraft:custom_model_data":{colors:[16767066]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[12f,1f,12f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 24
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 16
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
