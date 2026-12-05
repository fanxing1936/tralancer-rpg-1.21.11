scoreboard players set #on rpg_luf_life 1
# 第 7 颗罪果（贪婪）成熟：换成熟的果、染领主色，外圈一圈光晕
execute as @e[tag=rpg.luf.fr7] run data modify entity @s text set value {text:"",font:"rpg:lufinal_fx",color:"#E6A23C"}
execute as @e[tag=rpg.luf.fr7] run data merge entity @s {start_interpolation:0,interpolation_duration:6,transformation:{scale:[3.75f,3.75f,3.75f]}}
execute at @e[tag=rpg.luf.fr7,limit=1] run particle minecraft:dust{color:[0.90,0.64,0.24],scale:1.6} ~ ~ ~ 0.4 0.4 0.4 0 20 force @a[distance=..96]
execute at @e[tag=rpg.luf.fr7,limit=1] run playsound minecraft:block.amethyst_block.chime hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 2 0.6
execute at @e[tag=rpg.luf.fr7,limit=1] run summon minecraft:text_display ~ ~ ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.frh7"],text:{text:"",font:"rpg:usurper_fx",color:"#E6A23C"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[6.5f,6.5f,6.5f],right_rotation:[0f,0f,0f,1f]}}
execute at @e[tag=rpg.luf.fr7,limit=1] run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 40
execute at @e[tag=rpg.luf.fr7,limit=1] run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 20
execute at @e[tag=rpg.luf.fr7,limit=1] run tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
