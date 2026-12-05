scoreboard players set #on rpg_luf_life 1
# 爬行留下侵染痕（as/at BOSS，每 10 刻）
summon minecraft:item_display ~ -39.95 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:lufinal_fx/corrupt_ground","minecraft:custom_model_data":{colors:[8070172]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3.0f,1f,3.0f],right_rotation:[0f,0f,0f,1f]},Rotation:[0f,0f]}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 160
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 0
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
