scoreboard players set #on rpg_luf_life 1
# 扑击预警（宏 x,z）
$summon minecraft:item_display $(x) -39.94 $(z) {Tags:["rpg.luf.fx","rpg.luf.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:lufinal_fx/omen_ring","minecraft:custom_model_data":{colors:[12071466]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[6.0f,1f,6.0f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 20
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 0
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$playsound minecraft:entity.ravager.roar hostile @a[distance=..64] $(x) -39 $(z) 0.8 1.6
