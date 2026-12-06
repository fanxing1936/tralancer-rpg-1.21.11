scoreboard players set #on rpg_luf_life 1
# 坑心的光柱（宏 c = 颜色整数，y0 = 底部高度，h = 高度）
$summon minecraft:item_display ~ ~$(y0) ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.cb","rpg.luf.cbu","rpg.luf.cb_core"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:lufinal_fx/beam_soft","minecraft:custom_model_data":{colors:[16777215]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:16f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.5f,0.01f,2.5f],right_rotation:[0f,0f,0f,1f]}}
$summon minecraft:item_display ~ ~$(y0) ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.cb","rpg.luf.cbu","rpg.luf.cb_main"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:lufinal_fx/beam_soft","minecraft:custom_model_data":{colors:[$(c)]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:16f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[8.0f,0.01f,8.0f],right_rotation:[0f,0f,0f,1f]}}
$summon minecraft:item_display ~ ~$(y0) ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.cb","rpg.luf.cbu","rpg.luf.cb_halo"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:lufinal_fx/beam_haze","minecraft:custom_model_data":{colors:[$(c)]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:16f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[16.0f,0.01f,16.0f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 100000000
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 27
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
schedule function rpg:lufinal/cut/fx/beam_grow_u 1t append
$data modify storage rpg:lufinal beam set value {h:$(h),hh:$(hh)}
$particle minecraft:end_rod ~ ~$(y0) ~ 1.5 1 1.5 0.3 120 force @a[distance=..240]
$particle minecraft:flash{color:-1} ~ ~$(y0) ~ 0 0 0 0 1 force @a[distance=..240]
