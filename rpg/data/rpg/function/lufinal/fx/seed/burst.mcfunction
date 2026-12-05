scoreboard players set #on rpg_luf_life 1
# 种子炸开：毒雾贴花（5 秒）+ 一团毒气（宏 x,z）
$summon minecraft:item_display $(x) -39.94 $(z) {Tags:["rpg.luf.fx","rpg.luf.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:lufinal_fx/corrupt_ground","minecraft:custom_model_data":{colors:[6195758]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[6.0f,1f,6.0f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 100
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 0
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$summon minecraft:text_display $(x) -39.2 $(z) {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#7BC24A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3.75f,3.75f,3.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 4
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$particle minecraft:entity_effect{color:[0.3,0.6,0.2,1.0]} $(x) -39.5 $(z) 2 0.6 2 1 60
$playsound minecraft:entity.puffer_fish.blow_out hostile @a[distance=..64] $(x) -39.5 $(z) 1.5 0.5
