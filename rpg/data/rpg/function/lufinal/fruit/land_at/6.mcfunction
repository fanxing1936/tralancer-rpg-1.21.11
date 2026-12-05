scoreboard players set #on rpg_luf_life 1
$execute positioned $(x) -39.4 $(z) run summon minecraft:text_display ~ ~ ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:lufinal_fx",color:"#D97AD9"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[5.5f,5.5f,5.5f],right_rotation:[0f,0f,0f,1f]}}
$execute positioned $(x) -39.4 $(z) run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 10
$execute positioned $(x) -39.4 $(z) run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 19
$execute positioned $(x) -39.4 $(z) run tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$execute positioned $(x) -39.4 $(z) run summon minecraft:text_display ~ ~ ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#D97AD9"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3.75f,3.75f,3.75f],right_rotation:[0f,0f,0f,1f]}}
$execute positioned $(x) -39.4 $(z) run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
$execute positioned $(x) -39.4 $(z) run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 4
$execute positioned $(x) -39.4 $(z) run tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$execute positioned $(x) -39.92 $(z) run summon minecraft:item_display ~ ~ ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/shock_0","minecraft:custom_model_data":{colors:[14252761]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[6f,1f,6f],right_rotation:[0f,0f,0f,1f]}}
$execute positioned $(x) -39.92 $(z) run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
$execute positioned $(x) -39.92 $(z) run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 5
$execute positioned $(x) -39.92 $(z) run tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$particle minecraft:dust{color:[0.85,0.48,0.85],scale:1.8} $(x) -39.5 $(z) 1 0.3 1 0 30 force @a[distance=..96]
$playsound minecraft:entity.generic.explode hostile @a[distance=..96] $(x) -39.5 $(z) 1 1.3
