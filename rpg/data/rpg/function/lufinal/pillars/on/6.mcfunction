scoreboard players set #on rpg_luf_life 1
# 第 6 柱（贝利尔）亮起：罪印换色、柱身套一层流动光柱、钟声（at 坑心）
execute as @e[tag=rpg.luf.sigil,tag=rpg.luf.pil6] run data modify entity @s text.color set value "#D97AD9"
execute as @e[tag=rpg.luf.sigil,tag=rpg.luf.pil6] run data merge entity @s {start_interpolation:0,interpolation_duration:4,transformation:{scale:[3.25f,3.25f,3.25f]}}
summon minecraft:item_display ~-17.55 ~ ~4.01 {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.pilfx"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:lufinal_fx/pillar_seg","minecraft:custom_model_data":{colors:[14252761]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,3.8f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.5f,7.6f,1.5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 40
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 0
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
summon minecraft:text_display ~-17.55 ~8.6 ~4.01 {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#D97AD9"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3.75f,3.75f,3.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 4
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
particle minecraft:dust{color:[0.85,0.48,0.85],scale:1.8} ~-17.55 ~8.6 ~4.01 0.6 0.6 0.6 0 24 force @a[distance=..160]
playsound minecraft:block.bell.use hostile @a[distance=..160,gamemode=!spectator] ~-17.55 ~8.6 ~4.01 2 0.62
schedule function rpg:lufinal/pillars/dim/6 40t replace
