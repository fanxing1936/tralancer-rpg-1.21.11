playsound minecraft:item.crossbow.shoot player @a[distance=..16] ~ ~ ~ 1 0.6
playsound minecraft:item.crossbow.loading_end player @a[distance=..16] ~ ~ ~ 0.6 0.8
summon minecraft:text_display ^ ^1.4 ^2.2 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#B9A2FF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.25f,1.25f,1.25f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 4
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
function rpg:arts/p/xb_k5/go
