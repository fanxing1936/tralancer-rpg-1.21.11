scoreboard players set #on rpg_luf_life 1
# 末影螨散落（as/at BOSS）
summon minecraft:text_display ~ ~5 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#A98BFF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[6.25f,6.25f,6.25f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 4
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
particle minecraft:reverse_portal ~ ~4 ~ 3 2 3 0.2 80 force @a[distance=..96]
particle minecraft:dust{color:[0.88,0.44,1.00],scale:1.4} ~ ~4 ~ 3 2 3 0 40 force @a[distance=..96]
playsound minecraft:entity.endermite.ambient hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 2 0.5
