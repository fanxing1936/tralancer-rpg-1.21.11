particle minecraft:explosion ~ ~ ~ 0 0 0 0 1
particle minecraft:smoke ~ ~ ~ 0.5 0.3 0.5 0.02 8
playsound minecraft:entity.generic.explode player @a[distance=..16] ~ ~ ~ 0.5 1.6
summon minecraft:item_display ~ ~0.05 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:arts_fx/shock_0","minecraft:custom_model_data":{colors:[15781754]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[4f,1f,4f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 23
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute as @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..2] at @s run function rpg:arts/p/xb_s4b/hit
tag @e[tag=rpg.art.hit] remove rpg.art.hit
