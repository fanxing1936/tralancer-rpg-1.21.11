scoreboard players set #on rpg_bg_life 1
# 登场一刻：64 格内征兆画面淡出，落点一闪
execute as @e[tag=rpg.bg.fx,distance=..64] run scoreboard players set @s rpg_bg_life 6
execute as @e[tag=rpg.bg.fx,distance=..64] run scoreboard players set @s rpg_bg_kd 25
summon minecraft:text_display ~ ~1.2 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#FFFFFF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[6.25f,6.25f,6.25f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 16
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 4
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
particle minecraft:end_rod ~ ~1 ~ 0.4 0.8 0.4 0.08 24
playsound minecraft:entity.evoker.prepare_summon hostile @a[distance=..48] ~ ~ ~ 1 0.6
