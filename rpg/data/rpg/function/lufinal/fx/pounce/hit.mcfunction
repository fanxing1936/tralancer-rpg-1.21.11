scoreboard players set #on rpg_luf_life 1
# 扑击命中：紫色抓痕（宏 x,z）
$summon minecraft:item_display $(x) -39.94 $(z) {Tags:["rpg.luf.fx","rpg.luf.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:lufinal_fx/crack_purple","minecraft:custom_model_data":{colors:[14708991]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[6.0f,1f,6.0f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 40
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 0
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$summon minecraft:item_display $(x) -39.9 $(z) {Tags:["rpg.luf.fx","rpg.luf.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/shock_0","minecraft:custom_model_data":{colors:[12071466]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[7f,1f,7f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 5
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$particle minecraft:block{block_state:"minecraft:crimson_nylium"} $(x) -39.7 $(z) 1.5 0.3 1.5 0.2 60 force @a[distance=..64]
$playsound minecraft:entity.warden.attack_impact hostile @a[distance=..64] $(x) -39.7 $(z) 1.5 0.7
