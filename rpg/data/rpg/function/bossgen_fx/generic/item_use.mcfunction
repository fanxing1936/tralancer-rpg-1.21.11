scoreboard players set #on rpg_bg_life 1
summon minecraft:text_display ^ ^1.2 ^1.2 {Tags:["rpg.bg.fx","rpg.bg.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#FFF2A8"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3f,3f,3f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 16
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 4
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
playsound minecraft:block.respawn_anchor.charge player @a[distance=..16] ~ ~ ~ 0.8 0.8
