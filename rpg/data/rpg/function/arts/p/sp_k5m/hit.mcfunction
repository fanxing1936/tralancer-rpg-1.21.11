tag @s add rpg.art.hit
summon minecraft:text_display ~ ~1 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#FFF6DC"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,2f,2f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 15
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute if entity @s[tag=rpg.demon] run function rpg:arts/p/sp_k5m_d
execute if entity @s[tag=!rpg.demon,tag=rpg.demon.minion] run function rpg:arts/p/sp_k5m_d
execute if entity @s[tag=!rpg.demon,tag=!rpg.demon.minion] run function rpg:arts/p/sp_k5m_n
execute if entity @s[type=!minecraft:player] run data modify entity @s Fire set value 80s
particle block{block_state:{Name:"minecraft:bone_block"}} ~ ~0.8 ~ 0.3 0.4 0.3 0 8
particle dust_color_transition{from_color:[1.0,0.2,0.0],to_color:[0.3,0.06,0.0],scale:1.4} ~ ~1 ~ 0.3 0.4 0.3 0.02 8
