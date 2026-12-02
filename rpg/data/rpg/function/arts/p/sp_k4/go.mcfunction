execute rotated ~-50 0 positioned ^ ^1 ^2.6 run particle minecraft:sweep_attack ~ ~ ~ 0 0 0 0 1
execute rotated ~-25 0 positioned ^ ^1 ^2.6 run particle minecraft:sweep_attack ~ ~ ~ 0 0 0 0 1
execute rotated ~0 0 positioned ^ ^1 ^2.6 run particle minecraft:sweep_attack ~ ~ ~ 0 0 0 0 1
execute rotated ~25 0 positioned ^ ^1 ^2.6 run particle minecraft:sweep_attack ~ ~ ~ 0 0 0 0 1
execute rotated ~50 0 positioned ^ ^1 ^2.6 run particle minecraft:sweep_attack ~ ~ ~ 0 0 0 0 1
summon minecraft:text_display ^ ^1.2 ^2.4 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#BFEFFF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[4.5f,4.5f,4.5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 24
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute as @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..5] positioned ^ ^ ^5 if entity @s[distance=..5] at @s run function rpg:arts/p/sp_k4/hit
tag @e[tag=rpg.art.hit] remove rpg.art.hit
