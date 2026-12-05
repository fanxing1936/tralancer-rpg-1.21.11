scoreboard players set #on rpg_luf_life 1
# 一圈能量弹的出手闪光（as/at BOSS，宏 n）
summon minecraft:text_display ~ ~4 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#E070FF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[7.5f,7.5f,7.5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 4
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
summon minecraft:text_display ~ ~4 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#FFFFFF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.01f,0.01f,0.01f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 10
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 7
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
playsound minecraft:entity.evoker.cast_spell hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 1.5 1.6
playsound minecraft:block.beacon.deactivate hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 1 1.8
