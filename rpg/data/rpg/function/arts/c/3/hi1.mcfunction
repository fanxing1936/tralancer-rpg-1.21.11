playsound minecraft:entity.player.attack.strong player @a[distance=..16] ~ ~ ~ 1 0.5
playsound minecraft:block.anvil.land player @a[distance=..16] ~ ~ ~ 0.5 0.6
execute at @a[tag=rpg.art.me,limit=1] run summon minecraft:text_display ^ ^0.8 ^2.4 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#FF7A2E"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3.75f,3.75f,3.75f],right_rotation:[0f,0f,0f,1f]}}
execute at @a[tag=rpg.art.me,limit=1] run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
execute at @a[tag=rpg.art.me,limit=1] run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 24
execute at @a[tag=rpg.art.me,limit=1] run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute rotated ~ 0 positioned ~ ~0.15 ~ run function rpg:arts/p/ax_h1v/go
execute rotated ~ 0 run summon minecraft:marker ~ ~ ~ {Tags:["rpg.art.zone","rpg.art.znew"]}
execute rotated ~ 0 run scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zl 10
execute rotated ~ 0 run scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zp 10
execute rotated ~ 0 run scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zt 0
execute rotated ~ 0 run scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zm 7
execute rotated ~ 0 run scoreboard players operation @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zo = @s rpg_fg_id
execute rotated ~ 0 run scoreboard players operation @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zb = #base rpg_art
execute rotated ~ 0 run scoreboard players operation @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zc = #cb rpg_art
execute rotated ~ 0 run tag @e[type=minecraft:marker,tag=rpg.art.znew] remove rpg.art.znew
execute rotated ~ 0 run scoreboard players set #zones rpg_art 1
execute rotated ~ 0 as @e[type=minecraft:marker,tag=rpg.art.zone,distance=..0.01,limit=1,sort=nearest] run tp @s ~ ~ ~ ~ ~
summon minecraft:text_display ^ ^1.4 ^3.5 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#F0CF7A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[4.25f,4.25f,4.25f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 4
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
summon minecraft:text_display ^ ^1.4 ^3 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#F0CF7A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[5f,5f,5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 24
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
summon minecraft:text_display ^ ^1.4 ^3 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#F0CF7A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0.7071f,0.7071f],scale:[5f,5f,5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 24
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
summon minecraft:item_display ~ ~0.06 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:arts_fx/seal","minecraft:custom_model_data":{colors:[15781754]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[7f,1f,7f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 40
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 1
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
playsound minecraft:entity.player.attack.crit player @a[distance=..16] ~ ~ ~ 1.0 0.6
playsound minecraft:block.beacon.activate player @a[distance=..16] ~ ~ ~ 0.6 1.8
particle minecraft:end_rod ~ ~1 ~ 0.6 0.6 0.6 0.04 14
