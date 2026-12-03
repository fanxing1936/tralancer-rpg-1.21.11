scoreboard players set #on rpg_bg_life 1
playsound minecraft:block.bell.use hostile @a[distance=..96] ~ ~ ~ 3 0.5
playsound minecraft:block.bell.resonate hostile @a[distance=..48] ~ ~ ~ 1 0.6
summon minecraft:item_display ~ ~0.06 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/ring","minecraft:custom_model_data":{colors:[16767066]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,1f,2f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 30
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 17
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
