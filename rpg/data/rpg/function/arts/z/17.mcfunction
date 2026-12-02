summon minecraft:text_display ~ ~2.2 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#CDE58A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[4f,4f,4f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 16
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
summon minecraft:text_display ~ ~1 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#CDE58A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3.75f,3.75f,3.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 4
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
particle minecraft:end_rod ~ ~6 ~ 0.05 5 0.05 0 40
particle minecraft:explosion ~ ~0.5 ~ 0 0 0 0 1
particle minecraft:crit ~ ~0.3 ~ 2 0.2 2 0.3 40
playsound minecraft:entity.generic.explode player @a[distance=..16] ~ ~ ~ 0.6 1.4
playsound minecraft:item.trident.hit_ground player @a[distance=..16] ~ ~ ~ 1 0.6
execute positioned ^ ^0.5 ^0.0 run function rpg:arts/p/bw_h1z/go
