scoreboard players set #on rpg_bg_life 1
summon minecraft:item_display ~ ~0.05 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/cracks","minecraft:custom_model_data":{colors:[12601916]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[5f,1f,5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 2400
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 0
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
particle minecraft:lava ~ ~0.2 ~ 0.6 0 0.6 0 3
playsound minecraft:block.basalt.break hostile @a[distance=..32] ~ ~ ~ 1 0.5
