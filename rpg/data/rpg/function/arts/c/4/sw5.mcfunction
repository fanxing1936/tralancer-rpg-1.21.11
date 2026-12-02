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
playsound minecraft:entity.breeze.jump player @a[distance=..16] ~ ~ ~ 0.8 1.1
scoreboard players set #mx_j rpg_art 0
execute if entity @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..6,limit=1] run scoreboard players set #mx_j rpg_art 1
execute if score #mx_j rpg_art matches 1 facing entity @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..6,limit=1,sort=nearest] feet run function rpg:arts/p/mc_s5/go
execute if score #mx_j rpg_art matches 0 run playsound minecraft:item.mace.smash_ground player @a[distance=..16] ~ ~ ~ 1 0.8
execute if score #mx_j rpg_art matches 0 run particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~-0.3 ~ 0.5 0.1 0.5 0.1 10
execute if score #mx_j rpg_art matches 0 run summon minecraft:text_display ^ ^0.8 ^2 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#FFC94A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.5f,2.5f,2.5f],right_rotation:[0f,0f,0f,1f]}}
execute if score #mx_j rpg_art matches 0 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
execute if score #mx_j rpg_art matches 0 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 4
execute if score #mx_j rpg_art matches 0 run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute if score #mx_j rpg_art matches 0 run execute positioned ^ ^0.5 ^1 run function rpg:arts/p/mc_s5b/go
