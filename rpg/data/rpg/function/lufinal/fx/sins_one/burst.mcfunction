scoreboard players set #on rpg_luf_life 1
# 七罪归一收尾：冠冕金紫两色光爆（as/at BOSS）
summon minecraft:text_display ~ ~8 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#FFD85A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[12.5f,12.5f,12.5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 4
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
summon minecraft:text_display ~ ~8 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#E070FF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[8.75f,8.75f,8.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 4
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
summon minecraft:text_display ~ ~5 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#FFD85A"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,0.01f,2f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 60
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 9
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
summon minecraft:item_display ~ -39.9 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/shock_0","minecraft:custom_model_data":{colors:[16767066]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[18f,1f,18f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 5
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
particle minecraft:dust{color:[1.00,0.85,0.35],scale:2.2} ~ ~8 ~ 3 3 3 0.2 80 force @a[distance=..128]
particle minecraft:dust{color:[0.88,0.44,1.00],scale:2.2} ~ ~8 ~ 3 3 3 0.2 80 force @a[distance=..128]
playsound minecraft:entity.wither.death hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 1 1.6
playsound minecraft:item.totem.use hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 1.5 0.6
