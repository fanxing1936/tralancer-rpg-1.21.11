scoreboard players set #on rpg_luf_life 1
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run summon minecraft:text_display ~ ~7 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#FF5C52"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[6.25f,6.25f,6.25f],right_rotation:[0f,0f,0f,1f]}}
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 4
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
