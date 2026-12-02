tag @s add rpg.art.hit
summon minecraft:text_display ~ ~1 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#FFF6DC"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,2f,2f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 15
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
scoreboard players operation #d rpg_art = #base rpg_art
scoreboard players set #m rpg_art 35
scoreboard players operation #d rpg_art *= #m rpg_art
scoreboard players operation #d rpg_art /= #100 rpg_art
scoreboard players operation #m rpg_art = #cb rpg_art
scoreboard players add #m rpg_art 100
scoreboard players operation #d rpg_art *= #m rpg_art
scoreboard players operation #d rpg_art /= #100 rpg_art
function rpg:arts/hit
execute if entity @a[tag=rpg.art.me,scores={rpg_art_cls=1..5},limit=1] run function rpg:arts/impact
summon minecraft:text_display ~ ~1.3 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#FFAA00"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.75f,2.75f,2.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 15
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
playsound minecraft:block.note_block.harp player @a[distance=..16] ~ ~ ~ 0.8 1.6
particle minecraft:note ~ ~1.8 ~ 0.3 0.2 0.3 1 2
particle minecraft:crit ~ ~1 ~ 0.2 0.3 0.2 0.1 4
