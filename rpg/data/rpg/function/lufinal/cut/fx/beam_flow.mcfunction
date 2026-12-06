scoreboard players set #on rpg_luf_life 1
# 光柱自顶向下染色（宏 c）：外罩从 64 格处往下长到地面
$summon minecraft:item_display ~ ~ ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.cb","rpg.luf.cb_flow"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:lufinal_fx/beam_soft","minecraft:custom_model_data":{colors:[$(c)]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:16f,transformation:{translation:[0f,64f,0f],left_rotation:[0f,0f,0f,1f],scale:[8.6f,0.01f,8.6f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 100000000
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 27
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
schedule function rpg:lufinal/cut/fx/beam_flow_go 1t append
