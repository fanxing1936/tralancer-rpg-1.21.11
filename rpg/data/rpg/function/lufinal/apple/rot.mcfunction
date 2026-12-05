scoreboard players set #on rpg_luf_life 1
# 20 秒没人捡：化成一滩虚空斑（宏 x,z）
$kill @e[tag=rpg.luf.apple,x=$(x),y=-40,z=$(z),distance=..3]
$summon minecraft:item_display $(x) -39.94 $(z) {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.rot"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:lufinal_fx/void_puddle","minecraft:custom_model_data":{colors:[16777215]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3.0f,1f,3.0f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 400
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 0
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$particle minecraft:reverse_portal $(x) -39.7 $(z) 0.6 0.2 0.6 0.05 30 force @a[distance=..96]
$playsound minecraft:block.honey_block.slide hostile @a[distance=..96] $(x) -39.7 $(z) 1 0.5
