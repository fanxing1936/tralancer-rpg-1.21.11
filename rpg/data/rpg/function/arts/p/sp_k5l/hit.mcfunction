tag @s add rpg.art.hit
summon minecraft:text_display ~ ~1 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#FFF6DC"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,2f,2f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 15
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute if score #rg_pay rpg_art matches 1 run function rpg:arts/p/sp_k5l_p
execute unless score #rg_pay rpg_art matches 1 run function rpg:arts/p/sp_k5l_n
particle dust_color_transition{from_color:[0.290,0.698,0.463],to_color:[0.588,0.792,0.463],scale:1.2} ~ ~1 ~ 0.3 0.4 0.3 0.03 10
