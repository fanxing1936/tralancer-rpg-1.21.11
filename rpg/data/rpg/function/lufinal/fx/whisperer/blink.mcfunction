scoreboard players set #on rpg_luf_life 1
# 低语者瞬移：一圈叶片（as/at 低语者）
particle minecraft:cherry_leaves ~ ~1 ~ 0.8 0.8 0.8 0 30 force @a[distance=..64]
particle minecraft:dust{color:[0.25,0.48,0.21],scale:1.4} ~ ~1 ~ 0.7 0.9 0.7 0 24 force @a[distance=..64]
summon minecraft:item_display ~ ~0.08 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/ring","minecraft:custom_model_data":{colors:[6195758]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[5f,1f,5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 20
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 22
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
playsound minecraft:block.azalea_leaves.break hostile @a[distance=..48] ~ ~ ~ 1.5 0.7
