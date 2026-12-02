summon minecraft:text_display ~ ~ ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#F0CF7A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.75f,1.75f,1.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 4
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
scoreboard players set #rg_ok rpg_art 0
execute if score #stop rpg_art matches 1 run scoreboard players set #rg_ok rpg_art 1
execute unless block ~ ~ ~ #rpg:arts/pass run scoreboard players set #rg_ok rpg_art 1
execute if score #rg_ok rpg_art matches 1 run function rpg:arts/p/xb_k1/pull
execute if score #rg_ok rpg_art matches 0 at @s run playsound minecraft:block.chain.break player @s ~ ~ ~ 0.6 1.4
