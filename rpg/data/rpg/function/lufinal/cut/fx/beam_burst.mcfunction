scoreboard players set #on rpg_luf_life 1
kill @e[tag=rpg.luf.cb]
kill @e[tag=rpg.luf.ccrack]
kill @e[tag=rpg.luf.ceye]
kill @e[tag=rpg.luf.dragon]
summon minecraft:text_display ~ ~24 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#E070FF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:12f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[30f,30f,30f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 4
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
particle minecraft:dragon_breath ~ ~20 ~ 6 20 6 0.2 300 force @a[distance=..240]
particle minecraft:dust{color:[0.66,0.55,1.00],scale:2.5} ~ ~20 ~ 8 20 8 0.3 200 force @a[distance=..240]
playsound minecraft:entity.generic.explode master @a[distance=..240] ~ ~20 ~ 3 0.5
