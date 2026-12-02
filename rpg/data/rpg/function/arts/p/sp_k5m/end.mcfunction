summon minecraft:text_display ~ ~ ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#F0CF7A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.75f,1.75f,1.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 4
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
particle flash{color:16724736} ~ ~ ~ 0 0 0 0 1
particle dust_color_transition{from_color:[1.0,0.2,0.0],to_color:[0.3,0.06,0.0],scale:1.6} ~ ~ ~ 0.4 0.4 0.4 0.05 16
summon minecraft:text_display ~ ~1 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#F0CF7A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3.75f,3.75f,3.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 16
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
playsound minecraft:item.trident.hit_ground player @a[distance=..16] ~ ~ ~ 0.8 0.8
