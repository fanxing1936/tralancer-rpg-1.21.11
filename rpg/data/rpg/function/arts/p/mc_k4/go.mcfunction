execute rotated 0 0 positioned ^ ^-0.3 ^2.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 45 0 positioned ^ ^-0.3 ^2.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 90 0 positioned ^ ^-0.3 ^2.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 135 0 positioned ^ ^-0.3 ^2.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 180 0 positioned ^ ^-0.3 ^2.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 225 0 positioned ^ ^-0.3 ^2.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 270 0 positioned ^ ^-0.3 ^2.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 315 0 positioned ^ ^-0.3 ^2.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 0 0 positioned ^ ^-0.3 ^4.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 30 0 positioned ^ ^-0.3 ^4.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 60 0 positioned ^ ^-0.3 ^4.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 90 0 positioned ^ ^-0.3 ^4.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 120 0 positioned ^ ^-0.3 ^4.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 150 0 positioned ^ ^-0.3 ^4.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 180 0 positioned ^ ^-0.3 ^4.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 210 0 positioned ^ ^-0.3 ^4.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 240 0 positioned ^ ^-0.3 ^4.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 270 0 positioned ^ ^-0.3 ^4.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 300 0 positioned ^ ^-0.3 ^4.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 330 0 positioned ^ ^-0.3 ^4.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute positioned ~ ~-0.5 ~ run summon minecraft:item_display ~ ~0.05 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:arts_fx/shock_0","minecraft:custom_model_data":{colors:[16763210]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[6f,1f,6f],right_rotation:[0f,0f,0f,1f]}}
execute positioned ~ ~-0.5 ~ run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
execute positioned ~ ~-0.5 ~ run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 23
execute positioned ~ ~-0.5 ~ run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
summon minecraft:item_display ~ ~-0.45 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:arts_fx/shock_0","minecraft:custom_model_data":{colors:[15781754]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[10f,1f,10f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 23
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute as @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..5] at @s run function rpg:arts/p/mc_k4/hit
tag @e[tag=rpg.art.hit] remove rpg.art.hit
