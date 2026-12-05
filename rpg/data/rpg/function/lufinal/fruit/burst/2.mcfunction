scoreboard players set #on rpg_luf_life 1
# 第 2 颗罪果被打掉
execute at @e[tag=rpg.luf.fr2,limit=1] run summon minecraft:text_display ~ ~ ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:lufinal_fx",color:"#4F9EF0"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[4f,4f,4f],right_rotation:[0f,0f,0f,1f]}}
execute at @e[tag=rpg.luf.fr2,limit=1] run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 10
execute at @e[tag=rpg.luf.fr2,limit=1] run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 19
execute at @e[tag=rpg.luf.fr2,limit=1] run tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
execute at @e[tag=rpg.luf.fr2,limit=1] run summon minecraft:text_display ~ ~ ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#4F9EF0"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3f,3f,3f],right_rotation:[0f,0f,0f,1f]}}
execute at @e[tag=rpg.luf.fr2,limit=1] run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
execute at @e[tag=rpg.luf.fr2,limit=1] run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 4
execute at @e[tag=rpg.luf.fr2,limit=1] run tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
execute at @e[tag=rpg.luf.fr2,limit=1] run particle minecraft:item{item:"minecraft:sweet_berries"} ~ ~ ~ 0.3 0.3 0.3 0.15 16 force @a[distance=..96]
execute at @e[tag=rpg.luf.fr2,limit=1] run playsound minecraft:block.sweet_berry_bush.break hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 2 0.7
kill @e[tag=rpg.luf.fr2]
kill @e[tag=rpg.luf.frh2]
