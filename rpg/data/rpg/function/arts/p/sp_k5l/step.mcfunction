particle dust_color_transition{from_color:[0.290,0.698,0.463],to_color:[0.588,0.792,0.463],scale:1.2} ~ ~ ~ 0.02 0.02 0.02 0 1 force
scoreboard players operation #rm rpg_art = #r rpg_art
scoreboard players set #3 rpg_art 3
scoreboard players operation #rm rpg_art %= #3 rpg_art
execute if score #rm rpg_art matches 0 run summon minecraft:text_display ~ ~ ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#FFF6DC"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.5f,1.5f,1.5f],right_rotation:[0f,0f,0f,1f]}}
execute if score #rm rpg_art matches 0 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
execute if score #rm rpg_art matches 0 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 15
execute if score #rm rpg_art matches 0 run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute as @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..1.1] at @s run function rpg:arts/p/sp_k5l/hit
execute if score #stop rpg_art matches 1 run return run function rpg:arts/p/sp_k5l/end
scoreboard players remove #r rpg_art 1
execute unless block ~ ~ ~ #rpg:arts/pass run return run function rpg:arts/p/sp_k5l/end
execute if score #r rpg_art matches ..0 run return run function rpg:arts/p/sp_k5l/end
execute positioned ^ ^ ^0.5 run function rpg:arts/p/sp_k5l/step
