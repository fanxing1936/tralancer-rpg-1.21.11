summon minecraft:text_display ^ ^1.3 ^2.4 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#E8F4FF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3f,3f,3f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 24
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
summon minecraft:text_display ^ ^1.3 ^2.4 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#E8F4FF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0.7071f,0.7071f],scale:[3f,3f,3f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 24
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
summon minecraft:text_display ^ ^1.2 ^1.6 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#FFF6DC"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,2f,2f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 25
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
playsound minecraft:entity.player.attack.sweep player @a[distance=..16] ~ ~ ~ 1 1.6
execute at @a[tag=rpg.art.me,limit=1] run summon minecraft:text_display ^ ^1.3 ^2 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#D8364A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.5f,2.5f,2.5f],right_rotation:[0f,0f,0f,1f]}}
execute at @a[tag=rpg.art.me,limit=1] run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
execute at @a[tag=rpg.art.me,limit=1] run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 24
execute at @a[tag=rpg.art.me,limit=1] run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute at @a[tag=rpg.art.me,limit=1] run summon minecraft:text_display ^ ^1.3 ^2 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#D8364A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0.7071f,0.7071f],scale:[2.5f,2.5f,2.5f],right_rotation:[0f,0f,0f,1f]}}
execute at @a[tag=rpg.art.me,limit=1] run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
execute at @a[tag=rpg.art.me,limit=1] run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 24
execute at @a[tag=rpg.art.me,limit=1] run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute positioned ^ ^1 ^1.5 run function rpg:arts/p/dg_s2/go
summon minecraft:marker ~ ~ ~ {Tags:["rpg.art.zone","rpg.art.znew"]}
scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zl 4
scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zp 2
scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zt 0
scoreboard players set @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zm 4
scoreboard players operation @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zo = @s rpg_fg_id
scoreboard players operation @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zb = #base rpg_art
scoreboard players operation @e[type=minecraft:marker,tag=rpg.art.znew] rpg_art_zc = #cb rpg_art
tag @e[type=minecraft:marker,tag=rpg.art.znew] remove rpg.art.znew
scoreboard players set #zones rpg_art 1
