summon minecraft:text_display ~ ~2.4 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#CDE58A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.75f,2.75f,2.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 15
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
particle minecraft:crit ~ ~3 ~ 2.2 1.2 2.2 0 20
playsound minecraft:entity.arrow.hit player @a[distance=..16] ~ ~ ~ 0.6 1.1
execute positioned ^ ^0.0 ^0.0 run function rpg:arts/p/bw_k4z/go
