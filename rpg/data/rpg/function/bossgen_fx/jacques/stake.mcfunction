scoreboard players set #on rpg_bg_life 1
summon minecraft:item_display ~ ~ ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/pillar","minecraft:custom_model_data":{colors:[3811872]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,-2.4f,0f],left_rotation:[0f,0f,0f,1f],scale:[8f,7.4f,8f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 2400
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 15
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
summon minecraft:text_display ~ ~5.6 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#FFFFFF"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.75f,2.75f,2.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 2400
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 18
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
particle minecraft:large_smoke ~ ~0.2 ~ 0.4 0.1 0.4 0.02 8
playsound minecraft:block.wood.place hostile @a[distance=..32] ~ ~ ~ 1 0.5
playsound minecraft:item.firecharge.use hostile @a[distance=..32] ~ ~ ~ 0.7 0.6
