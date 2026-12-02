execute rotated 0 0 positioned ^ ^-0.3 ^2.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 36 0 positioned ^ ^-0.3 ^2.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 72 0 positioned ^ ^-0.3 ^2.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 108 0 positioned ^ ^-0.3 ^2.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 144 0 positioned ^ ^-0.3 ^2.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 180 0 positioned ^ ^-0.3 ^2.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 216 0 positioned ^ ^-0.3 ^2.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 252 0 positioned ^ ^-0.3 ^2.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 288 0 positioned ^ ^-0.3 ^2.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
execute rotated 324 0 positioned ^ ^-0.3 ^2.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 2
summon minecraft:item_display ~ ~-0.45 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:arts_fx/shock_0","minecraft:custom_model_data":{colors:[15781754]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[7.0f,1f,7.0f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 23
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute as @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..3.5] at @s run function rpg:arts/p/mc_s3/hit
tag @e[tag=rpg.art.hit] remove rpg.art.hit
