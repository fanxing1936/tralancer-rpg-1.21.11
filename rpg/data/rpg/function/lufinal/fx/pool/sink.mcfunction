scoreboard players set #on rpg_luf_life 1
# 沉入虚空池：两圈涟漪（as/at BOSS）
summon minecraft:item_display ~ -39.9 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/ring","minecraft:custom_model_data":{colors:[11111423]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1f,1f,1f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 24
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 22
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
summon minecraft:item_display ~ -39.88 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/ring","minecraft:custom_model_data":{colors:[14708991]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1f,1f,1f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 30
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 23
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
particle minecraft:reverse_portal ~ ~1 ~ 3 1 3 0.1 80 force @a[distance=..128]
playsound minecraft:block.portal.travel hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 0.4 1.6
