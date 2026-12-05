scoreboard players set #on rpg_luf_life 1
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run summon minecraft:text_display ~ ~7 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:lufinal_fx",color:"#4F9EF0"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[6.25f,6.25f,6.25f],right_rotation:[0f,0f,0f,1f]}}
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 40
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 20
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run summon minecraft:text_display ~ ~6 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#FF5C52"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,2f,2f],right_rotation:[0f,0f,0f,1f]}}
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 8
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run playsound minecraft:entity.wither.spawn hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 1.2 1.4
