function rpg:arts/hit
particle minecraft:crit ~ ~1 ~ 0.3 0.4 0.3 0.1 6
playsound minecraft:item.shield.block player @a[distance=..16] ~ ~ ~ 0.8 0.7
summon minecraft:text_display ~ ~1 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#FFC94A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3f,3f,3f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 15
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
