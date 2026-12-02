playsound minecraft:item.mace.smash_air player @a[distance=..16] ~ ~ ~ 1 1.0
playsound minecraft:entity.breeze.jump player @a[distance=..16] ~ ~ ~ 0.8 1.0
particle minecraft:gust ~ ~0.2 ~ 0 0 0 0 1
summon minecraft:item_display ~ ~0.05 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:arts_fx/shock_0","minecraft:custom_model_data":{colors:[16763210]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3f,1f,3f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 23
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
function rpg:arts/p/mc_k1/go
effect give @s minecraft:slow_falling 1 0 true
