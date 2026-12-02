execute rotated 0 0 positioned ^ ^0 ^1.8 run particle minecraft:sweep_attack ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 60 0 positioned ^ ^0 ^1.8 run particle minecraft:sweep_attack ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 120 0 positioned ^ ^0 ^1.8 run particle minecraft:sweep_attack ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 180 0 positioned ^ ^0 ^1.8 run particle minecraft:sweep_attack ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 240 0 positioned ^ ^0 ^1.8 run particle minecraft:sweep_attack ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 300 0 positioned ^ ^0 ^1.8 run particle minecraft:sweep_attack ~ ~ ~ 0.1 0.05 0.1 0 1
summon minecraft:item_display ~ ~-0.95 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:arts_fx/shock_0","minecraft:custom_model_data":{colors:[15781754]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[5.0f,1f,5.0f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 23
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute as @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..2.5] at @s run function rpg:arts/p/dg_k4/hit
tag @e[tag=rpg.art.hit] remove rpg.art.hit
