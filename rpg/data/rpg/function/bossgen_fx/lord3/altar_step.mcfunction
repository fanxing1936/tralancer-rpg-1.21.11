scoreboard players set #on rpg_bg_life 1
# 第 n 根柱（at 柱顶）点燃：柱色火光 + 光环
summon minecraft:text_display ~ ~0.5 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#A7AFC9"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[4f,4f,4f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 2400
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 24
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
summon minecraft:item_display ~ ~0.05 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/glow","minecraft:custom_model_data":{colors:[10989513]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[4f,1f,4f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 2400
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 0
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
particle minecraft:dust_color_transition{from_color:[0.65,0.69,0.79],to_color:[0.42,0.42,0.44],scale:1.6} ~ ~0.6 ~ 0.3 0.6 0.3 0 24
particle minecraft:soul_fire_flame ~ ~0.4 ~ 0.2 0.3 0.2 0.01 8
playsound minecraft:item.firecharge.use hostile @a[distance=..32] ~ ~ ~ 1 0.6
