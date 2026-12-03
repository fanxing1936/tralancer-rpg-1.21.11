scoreboard players set #on rpg_bg_life 1
summon minecraft:item_display ~ ~ ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/pillar","minecraft:custom_model_data":{colors:[14252761]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,-2.4f,0f],left_rotation:[0f,0f,0f,1f],scale:[8f,9f,8f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 2400
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 15
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
particle minecraft:dust_color_transition{from_color:[0.85,0.48,0.85],to_color:[0.36,0.17,0.44],scale:2.2} ~ ~2 ~ 0.4 1.4 0.4 0 24
playsound minecraft:block.respawn_anchor.charge hostile @a[distance=..32] ~ ~ ~ 1 0.5
