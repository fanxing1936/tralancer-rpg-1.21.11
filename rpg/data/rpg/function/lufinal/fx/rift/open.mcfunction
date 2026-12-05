scoreboard players set #on rpg_luf_life 1
# 在 (x,z) 打开第 id 道虚空裂隙（宏 id,x,z）：竖立的 8 帧裂隙，长出来
$summon minecraft:item_display $(x) -40 $(z) {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.rift","rpg.luf.rift$(id)"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:lufinal_fx/rift","minecraft:custom_model_data":{colors:[16777215]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,2.6f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.05f,0.05f,0.05f],right_rotation:[0f,0f,0f,1f]},billboard:"vertical"}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 400
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 0
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$execute as @e[tag=rpg.luf.rift$(id)] run data merge entity @s {start_interpolation:0,interpolation_duration:10,transformation:{scale:[3.2f,5.2f,3.2f]}}
$particle minecraft:reverse_portal $(x) -37.5 $(z) 0.8 2 0.8 0.1 60 force @a[distance=..96]
$playsound minecraft:block.end_portal.spawn hostile @a[distance=..96] $(x) -38 $(z) 0.6 1.6
