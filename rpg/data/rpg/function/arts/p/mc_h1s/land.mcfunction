playsound minecraft:item.mace.smash_ground_heavy player @a[distance=..16] ~ ~ ~ 1 0.5
playsound minecraft:block.anvil.land player @a[distance=..16] ~ ~ ~ 0.6 0.5
particle minecraft:explosion ~ ~0.5 ~ 1.5 0.2 1.5 0 4
summon minecraft:item_display ~ ~0.05 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:arts_fx/shock_0","minecraft:custom_model_data":{colors:[16763210]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[14f,1f,14f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 23
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
summon minecraft:item_display ~ ~0.06 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:arts_fx/seal","minecraft:custom_model_data":{colors:[16763210]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[8f,1f,8f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 30
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 1
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute rotated 0 0 positioned ^ ^0.1 ^3.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 3
execute rotated 30 0 positioned ^ ^0.1 ^3.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 3
execute rotated 60 0 positioned ^ ^0.1 ^3.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 3
execute rotated 90 0 positioned ^ ^0.1 ^3.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 3
execute rotated 120 0 positioned ^ ^0.1 ^3.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 3
execute rotated 150 0 positioned ^ ^0.1 ^3.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 3
execute rotated 180 0 positioned ^ ^0.1 ^3.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 3
execute rotated 210 0 positioned ^ ^0.1 ^3.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 3
execute rotated 240 0 positioned ^ ^0.1 ^3.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 3
execute rotated 270 0 positioned ^ ^0.1 ^3.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 3
execute rotated 300 0 positioned ^ ^0.1 ^3.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 3
execute rotated 330 0 positioned ^ ^0.1 ^3.5 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.1 0.05 0.1 0 3
execute rotated 0 0 positioned ^ ^0.2 ^6.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 22 0 positioned ^ ^0.2 ^6.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 45 0 positioned ^ ^0.2 ^6.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 67 0 positioned ^ ^0.2 ^6.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 90 0 positioned ^ ^0.2 ^6.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 112 0 positioned ^ ^0.2 ^6.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 135 0 positioned ^ ^0.2 ^6.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 157 0 positioned ^ ^0.2 ^6.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 180 0 positioned ^ ^0.2 ^6.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 202 0 positioned ^ ^0.2 ^6.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 225 0 positioned ^ ^0.2 ^6.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 247 0 positioned ^ ^0.2 ^6.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 270 0 positioned ^ ^0.2 ^6.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 292 0 positioned ^ ^0.2 ^6.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 315 0 positioned ^ ^0.2 ^6.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 337 0 positioned ^ ^0.2 ^6.5 run particle minecraft:cloud ~ ~ ~ 0.1 0.05 0.1 0 1
execute rotated 0 0 positioned ^ ^ ^4 run summon minecraft:text_display ~ ~1.1 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#FFC94A"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.75f,2.75f,2.75f],right_rotation:[0f,0f,0f,1f]}}
execute rotated 0 0 positioned ^ ^ ^4 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
execute rotated 0 0 positioned ^ ^ ^4 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 16
execute rotated 0 0 positioned ^ ^ ^4 run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute rotated 90 0 positioned ^ ^ ^4 run summon minecraft:text_display ~ ~1.1 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#FFC94A"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.75f,2.75f,2.75f],right_rotation:[0f,0f,0f,1f]}}
execute rotated 90 0 positioned ^ ^ ^4 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
execute rotated 90 0 positioned ^ ^ ^4 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 16
execute rotated 90 0 positioned ^ ^ ^4 run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute rotated 180 0 positioned ^ ^ ^4 run summon minecraft:text_display ~ ~1.1 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#FFC94A"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.75f,2.75f,2.75f],right_rotation:[0f,0f,0f,1f]}}
execute rotated 180 0 positioned ^ ^ ^4 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
execute rotated 180 0 positioned ^ ^ ^4 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 16
execute rotated 180 0 positioned ^ ^ ^4 run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute rotated 270 0 positioned ^ ^ ^4 run summon minecraft:text_display ~ ~1.1 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#FFC94A"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.75f,2.75f,2.75f],right_rotation:[0f,0f,0f,1f]}}
execute rotated 270 0 positioned ^ ^ ^4 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
execute rotated 270 0 positioned ^ ^ ^4 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 16
execute rotated 270 0 positioned ^ ^ ^4 run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute positioned ^ ^0.5 ^0.0 run function rpg:arts/p/mc_h1x/go
