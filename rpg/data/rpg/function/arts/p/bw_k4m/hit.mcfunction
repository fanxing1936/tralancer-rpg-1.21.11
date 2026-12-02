tag @s add rpg.art.hit
summon minecraft:text_display ~ ~1 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#FFF6DC"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,2f,2f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 15
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute store result score #rg_hp rpg_art run data get entity @s Health 10
execute store result score #rg_mx rpg_art run attribute @s minecraft:max_health get 3
execute if score #rg_hp rpg_art <= #rg_mx rpg_art run particle minecraft:wax_on ~ ~1 ~ 0.3 0.4 0.3 0.05 6
execute if score #rg_hp rpg_art <= #rg_mx rpg_art run function rpg:arts/p/bw_k4m_g
execute if score #rg_hp rpg_art <= #rg_mx rpg_art run function rpg:arts/p/bw_k4m_l
execute if score #rg_hp rpg_art > #rg_mx rpg_art run function rpg:arts/p/bw_k4m_n
