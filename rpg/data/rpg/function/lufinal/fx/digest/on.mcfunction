scoreboard players set #on rpg_luf_life 1
# 消化破绽：身上红色裂缝张开（as/at BOSS）
kill @e[tag=rpg.luf.digest]
summon minecraft:text_display ~ ~1.6 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.digest"],text:{text:"",font:"rpg:lufinal_fx",color:"#B8322A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[5f,5f,5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 100
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 20
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
tag @s add rpg.luf.digesting
playsound minecraft:entity.warden.heartbeat hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 2 0.6
playsound minecraft:entity.ravager.stunned hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 1.5 0.6
