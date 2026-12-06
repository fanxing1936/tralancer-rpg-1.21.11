scoreboard players set #on rpg_bg_life 1
scoreboard players set @s rpg_hud_hold 40
title @s actionbar ["",{"text":"天上有一颗星在变亮。","color":"#9C9A94","bold":false,"italic":true}]
playsound minecraft:block.beacon.ambient hostile @s ~ ~ ~ 1 1.6
summon minecraft:text_display ~ ~36 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew","rpg.bg.star"],text:{text:"",font:"rpg:usurper_fx",color:"#FFFFFF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:8f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[15f,15f,15f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 2400
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 0
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
