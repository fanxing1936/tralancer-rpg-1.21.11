scoreboard players set #on rpg_luf_life 1
$summon minecraft:item_display ~ ~0.1 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/ring","minecraft:custom_model_data":{colors:[$(c)]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:16f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[4f,1f,4f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 30
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 26
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
