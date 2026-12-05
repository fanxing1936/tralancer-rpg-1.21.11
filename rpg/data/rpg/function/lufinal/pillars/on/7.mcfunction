scoreboard players set #on rpg_luf_life 1
# 第 7 柱（玛门）亮起：罪印换色、柱身套一层流动光柱、钟声（at 坑心）
execute as @e[tag=rpg.luf.sigil,tag=rpg.luf.pil7] run data modify entity @s text.color set value "#E6A23C"
execute as @e[tag=rpg.luf.sigil,tag=rpg.luf.pil7] run data merge entity @s {start_interpolation:0,interpolation_duration:4,transformation:{scale:[3.25f,3.25f,3.25f]}}
summon minecraft:item_display ~-14.07 ~ ~-11.22 {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.pilfx"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:lufinal_fx/pillar_seg","minecraft:custom_model_data":{colors:[15114812]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,3.8f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.5f,7.6f,1.5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 40
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 0
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
summon minecraft:text_display ~-14.07 ~8.6 ~-11.22 {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#E6A23C"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3.75f,3.75f,3.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 4
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
particle minecraft:dust{color:[0.90,0.64,0.24],scale:1.8} ~-14.07 ~8.6 ~-11.22 0.6 0.6 0.6 0 24 force @a[distance=..160]
playsound minecraft:block.bell.use hostile @a[distance=..160,gamemode=!spectator] ~-14.07 ~8.6 ~-11.22 2 0.56
schedule function rpg:lufinal/pillars/dim/7 40t replace
