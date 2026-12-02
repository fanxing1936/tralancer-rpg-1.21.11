summon minecraft:text_display ~ ~ ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#F0CF7A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.75f,1.75f,1.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 4
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
playsound minecraft:block.tripwire.attach player @a[distance=..16] ~ ~ ~ 1 1.2
particle dust{color:[0.62,0.62,0.66],scale:0.7} ~ ~0.1 ~ 1.5 0.02 1.5 0 16
summon minecraft:item_display ~ ~0.07 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:arts_fx/circle","minecraft:custom_model_data":{colors:[15781754]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[5f,1f,5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 60
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 2
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
summon minecraft:marker ~ ~ ~ {Tags:["rpg.art.zone","rpg.art.znew"]}
scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zl 60
scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zp 10
scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zt 0
scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zm 14
scoreboard players operation @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zo = @s rpg_fg_id
scoreboard players operation @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zb = #base rpg_art
scoreboard players operation @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zc = #cb rpg_art
tag @e[type=minecraft:marker,tag=rpg.art.znew] remove rpg.art.znew
scoreboard players set #zones rpg_art 1
