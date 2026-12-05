scoreboard players set #on rpg_luf_life 1
# 冲锋结束
summon minecraft:item_display ~ -39.92 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/shock_0","minecraft:custom_model_data":{colors:[11111423]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[10f,1f,10f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 5
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
playsound minecraft:entity.generic.explode hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 1 0.7
