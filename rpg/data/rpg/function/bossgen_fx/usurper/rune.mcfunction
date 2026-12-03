scoreboard players set #on rpg_bg_life 1
summon minecraft:text_display ~ ~ ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#62D9E8"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3f,3f,3f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 2400
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 23
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
playsound minecraft:block.amethyst_block.chime hostile @a[distance=..24] ~ ~ ~ 1 0.6
