summon minecraft:text_display ^ ^0.4 ^-1.2 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#FFF6DC"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.25f,1.25f,1.25f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 28
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
scoreboard players set #r rpg_art 28
execute rotated ~ 90 run function rpg:arts/p/mc_h1d/step
tag @e[tag=rpg.art.hit] remove rpg.art.hit
