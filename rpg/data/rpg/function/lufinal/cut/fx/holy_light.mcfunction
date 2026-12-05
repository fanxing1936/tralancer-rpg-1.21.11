scoreboard players set #on rpg_luf_life 1
summon minecraft:text_display ~ ~50 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#FFF2A8"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:16f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[12f,0.01f,12f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 60
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 9
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
particle minecraft:end_rod ~ ~30 ~ 4 30 4 0.02 200 force @a[distance=..240]
