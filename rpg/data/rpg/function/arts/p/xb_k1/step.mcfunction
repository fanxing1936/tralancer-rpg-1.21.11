particle dust{color:[0.62,0.62,0.66],scale:0.7} ~ ~ ~ 0.02 0.02 0.02 0 1 force
scoreboard players operation #rm rpg_art = #r rpg_art
scoreboard players set #3 rpg_art 3
scoreboard players operation #rm rpg_art %= #3 rpg_art
execute if score #rm rpg_art matches 0 run summon minecraft:text_display ~ ~ ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#FFF6DC"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.5f,1.5f,1.5f],right_rotation:[0f,0f,0f,1f]}}
execute if score #rm rpg_art matches 0 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
execute if score #rm rpg_art matches 0 run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 15
execute if score #rm rpg_art matches 0 run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute as @e[type=#rpg:arts_target,tag=!rpg.ally,tag=!rpg.art.me,tag=!rpg.art.hit,tag=!rpg.tnpc,distance=..0.9,limit=1,sort=nearest] at @s run function rpg:arts/p/xb_k1/hit
execute if score #stop rpg_art matches 1 run return run function rpg:arts/p/xb_k1/end
scoreboard players remove #r rpg_art 1
execute unless block ~ ~ ~ #rpg:arts/pass run return run function rpg:arts/p/xb_k1/end
execute if score #r rpg_art matches ..0 run return run function rpg:arts/p/xb_k1/end
execute positioned ^ ^ ^0.5 run function rpg:arts/p/xb_k1/step
