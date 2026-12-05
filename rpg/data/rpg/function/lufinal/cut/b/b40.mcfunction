data modify entity @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] teleport_duration set value 0
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] ~0.000 ~6.000 ~26.000 -180.00 -28.30
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run summon minecraft:text_display ~ ~26 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.dragon"],text:{text:"",font:"rpg:lufinal_fx",color:"#5FD68C"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:8f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[27.5f,27.5f,27.5f],right_rotation:[0f,0f,0f,1f]}}
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 230
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 0
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:entity.warden.heartbeat master @s ~ ~ ~ 1.5 0.5
