scoreboard players set #on rpg_luf_life 1
summon minecraft:item_display ~ ~0.08 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/hexagram","minecraft:custom_model_data":{colors:[6280844]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:8f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[9f,1f,9f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 80
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 24
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
particle minecraft:dust{color:[0.37,0.84,0.55],scale:1.6} ~ ~0.5 ~ 4 0.2 4 0 60 force @a[distance=..200]
