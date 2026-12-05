scoreboard players set #on rpg_luf_life 1
# 虚空斑出现（宏 id,x,z）
$summon minecraft:item_display $(x) -39.94 $(z) {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.puddle","rpg.luf.pd$(id)"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:lufinal_fx/void_puddle","minecraft:custom_model_data":{colors:[16777215]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3.6f,1f,3.6f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 6000
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 0
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$playsound minecraft:block.honey_block.place hostile @a[distance=..96] $(x) -39.7 $(z) 1.5 0.5
