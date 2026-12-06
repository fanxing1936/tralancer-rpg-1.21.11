scoreboard players set #on rpg_bg_life 1
scoreboard players set @s rpg_hud_hold 40
title @s actionbar ["",{"text":"钟声。大教堂的钟在响。","color":"#9C9A94","bold":false,"italic":true}]
playsound minecraft:block.bell.use hostile @a[distance=..64] ~ ~ ~ 2 0.5
summon minecraft:item_display ~ ~0.05 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew","rpg.bg.seal"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/hexagram","minecraft:custom_model_data":{colors:[16767066]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[6f,1f,6f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 2400
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 1
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
