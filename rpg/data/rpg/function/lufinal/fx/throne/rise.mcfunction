scoreboard players set #on rpg_luf_life 1
# 傲慢者的僭越：王座剪影从地面升起（as/at BOSS）
kill @e[tag=rpg.luf.throne]
summon minecraft:text_display ~ ~ ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.throne"],text:{text:"",font:"rpg:lufinal_fx",color:"#FFD85A"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,-6f,0f],left_rotation:[0f,0f,0f,1f],scale:[7.5f,7.5f,7.5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 130
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 21
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
summon minecraft:text_display ~ ~3 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.throne"],text:{text:"",font:"rpg:lufinal_fx",color:"#5FD68C"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,-6f,0f],left_rotation:[0f,0f,0f,1f],scale:[11.25f,11.25f,11.25f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 130
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 21
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
particle minecraft:dust{color:[1.00,0.85,0.35],scale:1.6} ~ ~1 ~ 2 0.2 2 0 40 force @a[distance=..96]
playsound minecraft:block.beacon.activate hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 2 0.6
