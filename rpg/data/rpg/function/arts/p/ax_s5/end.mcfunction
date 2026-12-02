summon minecraft:text_display ~ ~ ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#F0CF7A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.75f,1.75f,1.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 4
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
particle minecraft:crit ~ ~ ~ 0.1 0.1 0.1 0 4
execute positioned ^ ^ ^-0.5 run summon minecraft:marker ~ ~ ~ {Tags:["rpg.art.zone","rpg.art.znew"]}
execute positioned ^ ^ ^-0.5 run scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zl 12
execute positioned ^ ^ ^-0.5 run scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zp 12
execute positioned ^ ^ ^-0.5 run scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zt 0
execute positioned ^ ^ ^-0.5 run scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zm 9
execute positioned ^ ^ ^-0.5 run scoreboard players operation @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zo = @s rpg_fg_id
execute positioned ^ ^ ^-0.5 run scoreboard players operation @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zb = #base rpg_art
execute positioned ^ ^ ^-0.5 run scoreboard players operation @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zc = #cb rpg_art
execute positioned ^ ^ ^-0.5 run tag @e[type=minecraft:marker,tag=rpg.art.znew] remove rpg.art.znew
execute positioned ^ ^ ^-0.5 run scoreboard players set #zones rpg_art 1
