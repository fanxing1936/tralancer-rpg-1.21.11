scoreboard players set #on rpg_luf_life 1
# 升起一块虚空水晶（宏 id,x,z）
$summon minecraft:item_display $(x) -40 $(z) {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.crys","rpg.luf.crys$(id)"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:lufinal_fx/void_crystal","minecraft:custom_model_data":{colors:[16777215]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,1.6f,0f],left_rotation:[0.3647f,0.2798f,0.1159f,0.8806f],scale:[1.6f,1.6f,1.6f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 6000
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 24
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$particle minecraft:reverse_portal $(x) -38.5 $(z) 0.6 1 0.6 0.1 30 force @a[distance=..96]
$playsound minecraft:block.amethyst_cluster.place hostile @a[distance=..96] $(x) -38.5 $(z) 2 0.5
