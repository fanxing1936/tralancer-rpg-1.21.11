scoreboard players set #on rpg_luf_life 1
# 三阶段金苹果落在 (x,z)（宏）：苹果 + 一圈慢转的紫色光晕
$kill @e[tag=rpg.luf.apple,x=$(x),y=-40,z=$(z),distance=..2]
$summon minecraft:text_display $(x) -39.1 $(z) {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.apple"],text:{text:"",font:"rpg:lufinal_fx",color:"#FFFFFF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3f,3f,3f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 480
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 0
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$summon minecraft:item_display $(x) -39.94 $(z) {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.apple"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/ring","minecraft:custom_model_data":{colors:[11111423]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3.2f,1f,3.2f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 480
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 24
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$particle minecraft:dust{color:[1.00,0.85,0.35],scale:1.4} $(x) -39 $(z) 0.4 1 0.4 0 20 force @a[distance=..96]
$playsound minecraft:item.trident.thunder hostile @a[distance=..96] $(x) -39 $(z) 0.5 1.8
