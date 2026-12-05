scoreboard players set #on rpg_luf_life 1
# 真身脚下的影子（as/at BOSS），每刻跟着
kill @e[tag=rpg.luf.shadow]
summon minecraft:item_display ~ -39.95 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.shadow"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:lufinal_fx/shadow_disc","minecraft:custom_model_data":{colors:[1708056]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[5.0f,1f,5.0f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 999999
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 0
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
