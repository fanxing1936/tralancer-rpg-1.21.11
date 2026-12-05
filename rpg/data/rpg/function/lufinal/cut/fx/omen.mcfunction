scoreboard players set #on rpg_luf_life 1
summon minecraft:item_display ~ ~0.08 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:lufinal_fx/omen_ring","minecraft:custom_model_data":{colors:[16767066]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:16f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[16f,1f,16f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 140
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 24
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
