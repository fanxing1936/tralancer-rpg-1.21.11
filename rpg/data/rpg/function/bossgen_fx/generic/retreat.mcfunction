scoreboard players set #on rpg_bg_life 1
summon minecraft:text_display ~ ~1 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#FFFFFF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3.75f,3.75f,3.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 18
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 21
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
particle minecraft:large_smoke ~ ~1 ~ 0.6 1 0.6 0.03 32
playsound minecraft:entity.illusioner.mirror_move hostile @a[distance=..32] ~ ~ ~ 1 0.7
