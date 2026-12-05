scoreboard players set #on rpg_luf_life 1
# 狂暴：眼睛转红、裂缝透红光（as/at BOSS；身上的红光在 tick 里持续）
scoreboard players set #enraged_fx rpg_lufinal 1
summon minecraft:text_display ~ ~5 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#B8322A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[10f,10f,10f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 4
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
playsound minecraft:entity.ravager.roar hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 2 0.5
playsound minecraft:entity.wither.spawn hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 1 0.6
