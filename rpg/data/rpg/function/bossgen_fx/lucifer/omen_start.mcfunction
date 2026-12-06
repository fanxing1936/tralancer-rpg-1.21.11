scoreboard players set #on rpg_bg_life 1
scoreboard players set @s rpg_hud_hold 40
title @s actionbar ["",{"text":"脚下的地在发烫。","color":"#9C9A94","bold":false,"italic":true}]
playsound minecraft:entity.warden.emerge hostile @a[distance=..64] ~ ~ ~ 1 0.5
summon minecraft:item_display ~ ~0.04 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/glow","minecraft:custom_model_data":{colors:[12601916]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[18f,1f,18f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 2400
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 0
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
