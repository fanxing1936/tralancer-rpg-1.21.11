playsound minecraft:item.trident.throw player @a[distance=..16] ~ ~ ~ 1 0.8
playsound minecraft:item.firecharge.use player @a[distance=..16] ~ ~ ~ 0.6 1.2
execute anchored eyes positioned ^ ^ ^2 run particle flash{color:16724736} ~ ~ ~ 0 0 0 0 1
summon minecraft:text_display ^ ^1.4 ^2.4 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#FFF6DC"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3.25f,3.25f,3.25f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 14
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 18
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
function rpg:arts/p/sp_k5m/go
