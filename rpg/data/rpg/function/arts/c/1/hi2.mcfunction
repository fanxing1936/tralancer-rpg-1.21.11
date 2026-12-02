playsound minecraft:block.anvil.land player @a[distance=..16] ~ ~ ~ 0.8 1.4
particle minecraft:enchanted_hit ~ ~0.5 ~ 2 0.1 2 0 30
execute positioned ^2 ^ ^1 run summon minecraft:text_display ~ ~0.9 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#E8F4FF"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,2f,2f],right_rotation:[0f,0f,0f,1f]}}
execute positioned ^2 ^ ^1 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 80
execute positioned ^2 ^ ^1 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 16
execute positioned ^2 ^ ^1 run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute positioned ^-2 ^ ^1 run summon minecraft:text_display ~ ~0.9 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#E8F4FF"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,2f,2f],right_rotation:[0f,0f,0f,1f]}}
execute positioned ^-2 ^ ^1 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 80
execute positioned ^-2 ^ ^1 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 16
execute positioned ^-2 ^ ^1 run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute positioned ^0 ^ ^2.4 run summon minecraft:text_display ~ ~0.9 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#E8F4FF"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,2f,2f],right_rotation:[0f,0f,0f,1f]}}
execute positioned ^0 ^ ^2.4 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 80
execute positioned ^0 ^ ^2.4 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 16
execute positioned ^0 ^ ^2.4 run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute positioned ^1.6 ^ ^-1.6 run summon minecraft:text_display ~ ~0.9 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#E8F4FF"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,2f,2f],right_rotation:[0f,0f,0f,1f]}}
execute positioned ^1.6 ^ ^-1.6 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 80
execute positioned ^1.6 ^ ^-1.6 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 16
execute positioned ^1.6 ^ ^-1.6 run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute positioned ^-1.6 ^ ^-1.6 run summon minecraft:text_display ~ ~0.9 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#E8F4FF"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,2f,2f],right_rotation:[0f,0f,0f,1f]}}
execute positioned ^-1.6 ^ ^-1.6 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 80
execute positioned ^-1.6 ^ ^-1.6 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 16
execute positioned ^-1.6 ^ ^-1.6 run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
summon minecraft:item_display ~ ~0.07 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:arts_fx/circle","minecraft:custom_model_data":{colors:[15781754]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[5f,1f,5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 80
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 2
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
summon minecraft:marker ~ ~ ~ {Tags:["rpg.art.zone","rpg.art.znew"]}
scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zl 80
scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zp 20
scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zt 0
scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zm 1
scoreboard players operation @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zo = @s rpg_fg_id
scoreboard players operation @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zb = #base rpg_art
scoreboard players operation @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zc = #cb rpg_art
tag @e[type=minecraft:marker,tag=rpg.art.znew] remove rpg.art.znew
scoreboard players set #zones rpg_art 1
summon minecraft:text_display ^ ^1.2 ^2.5 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#F0CF7A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[4.5f,4.5f,4.5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 12
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 27
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
summon minecraft:item_display ~ ~0.07 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:arts_fx/circle","minecraft:custom_model_data":{colors:[15781754]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[7f,1f,7f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 50
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 2
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
summon minecraft:item_display ~ ~0.05 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:arts_fx/shock_0","minecraft:custom_model_data":{colors:[15781754]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[9f,1f,9f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 23
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
playsound minecraft:entity.player.attack.crit player @a[distance=..16] ~ ~ ~ 1.0 0.6
playsound minecraft:block.beacon.activate player @a[distance=..16] ~ ~ ~ 0.6 1.8
particle minecraft:end_rod ~ ~1 ~ 0.6 0.6 0.6 0.04 14
