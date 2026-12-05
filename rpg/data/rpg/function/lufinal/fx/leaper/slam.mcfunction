scoreboard players set #on rpg_luf_life 1
# 跃叶砸地：泥土冲击环 + 叶片飞溅（宏 x,z）
$summon minecraft:item_display $(x) -39.92 $(z) {Tags:["rpg.luf.fx","rpg.luf.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/shock_0","minecraft:custom_model_data":{colors:[8018490]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[9f,1f,9f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 5
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$summon minecraft:item_display $(x) -39.9 $(z) {Tags:["rpg.luf.fx","rpg.luf.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/ring","minecraft:custom_model_data":{colors:[6195758]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[8f,1f,8f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 24
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 22
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$particle minecraft:block{block_state:"minecraft:rooted_dirt"} $(x) -39.7 $(z) 2 0.3 2 0.2 80 force @a[distance=..64]
$particle minecraft:cherry_leaves $(x) -39.2 $(z) 2 0.5 2 0 30 force @a[distance=..64]
$playsound minecraft:entity.generic.explode hostile @a[distance=..64] $(x) -39.7 $(z) 1 0.8
