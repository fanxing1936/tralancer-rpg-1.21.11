execute if entity @s[nbt={active_effects:[{id:"minecraft:night_vision",amplifier:4b}]}] run scoreboard players add #cb rpg_art 50
playsound minecraft:entity.arrow.shoot player @a[distance=..16] ~ ~ ~ 1 0.7
playsound minecraft:item.trident.throw player @a[distance=..16] ~ ~ ~ 0.5 1.6
execute anchored eyes positioned ^ ^ ^1.5 run particle minecraft:cloud ~ ~ ~ 0.2 0.2 0.2 0.05 8
summon minecraft:text_display ^ ^1.4 ^2.6 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#CDE58A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.75f,1.75f,1.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 4
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
function rpg:arts/p/bw_k5/go
