playsound minecraft:item.mace.smash_ground player @a[distance=..16] ~ ~ ~ 1 0.8
particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~-0.3 ~ 0.5 0.1 0.5 0.1 10
summon minecraft:text_display ^ ^0.8 ^2 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#FFC94A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.5f,2.5f,2.5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 4
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute positioned ^ ^0.5 ^0.0 run function rpg:arts/p/mc_s5h/go
