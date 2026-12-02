tag @s add rpg.art.hit
summon minecraft:text_display ~ ~1 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#FFF6DC"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,2f,2f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 15
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
scoreboard players operation #d rpg_art = #base rpg_art
scoreboard players set #m rpg_art 180
scoreboard players operation #d rpg_art *= #m rpg_art
scoreboard players operation #d rpg_art /= #100 rpg_art
scoreboard players operation #m rpg_art = #cb rpg_art
scoreboard players add #m rpg_art 100
scoreboard players operation #d rpg_art *= #m rpg_art
scoreboard players operation #d rpg_art /= #100 rpg_art
function rpg:arts/hit
execute if entity @a[tag=rpg.art.me,scores={rpg_art_cls=1..5},limit=1] run function rpg:arts/impact
execute rotated 0 0 positioned ^ ^1 ^0.9 run particle minecraft:sweep_attack ~ ~ ~ 0 0 0 0 1
execute rotated 120 0 positioned ^ ^1 ^0.9 run particle minecraft:sweep_attack ~ ~ ~ 0 0 0 0 1
execute rotated 240 0 positioned ^ ^1 ^0.9 run particle minecraft:sweep_attack ~ ~ ~ 0 0 0 0 1
summon minecraft:text_display ~ ~1 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#D8364A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.75f,2.75f,2.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 24
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
summon minecraft:text_display ~ ~1 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#D8364A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0.7071f,0.7071f],scale:[2.75f,2.75f,2.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 24
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
particle minecraft:crit ~ ~1 ~ 0.3 0.4 0.3 0.2 8
particle minecraft:dust{color:[0.55,0.04,0.06],scale:1.0} ~ ~1 ~ 0.2 0.3 0.2 0 4
