scoreboard players set #on rpg_luf_life 1
# 闪现爬出（宏 x,z）：紫色碎片
$summon minecraft:text_display $(x) -38.8 $(z) {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#E070FF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[5.625f,5.625f,5.625f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 4
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$summon minecraft:text_display $(x) -38.8 $(z) {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#A98BFF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[4f,4f,4f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 8
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 10
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$particle minecraft:reverse_portal $(x) -38.8 $(z) 1 1 1 0.2 60 force @a[distance=..96]
$particle minecraft:block{block_state:"minecraft:crimson_nylium"} $(x) -38.8 $(z) 1.2 0.4 1.2 0.2 40 force @a[distance=..96]
$playsound minecraft:entity.enderman.teleport hostile @a[distance=..96] $(x) -38.8 $(z) 1.5 0.5
