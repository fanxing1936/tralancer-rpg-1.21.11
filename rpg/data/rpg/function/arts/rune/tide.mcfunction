playsound minecraft:item.trident.riptide_2 player @a[distance=..16] ~ ~ ~ 0.8 1.2
execute positioned ^ ^0.5 ^0.0 run function rpg:arts/p/rn_tide/go
summon minecraft:item_display ~ ~0.07 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:arts_fx/circle","minecraft:custom_model_data":{colors:[6469872]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[6f,1f,6f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 20
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 2
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
