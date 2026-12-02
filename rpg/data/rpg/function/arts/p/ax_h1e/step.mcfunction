particle minecraft:block{block_state:{Name:"minecraft:stone"}} ~ ~ ~ 0.3 0.4 0.3 0.1 8
summon minecraft:text_display ~ ~0.9 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#FF7A2E"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.25f,2.25f,2.25f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 16
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 16
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
scoreboard players remove #mx_t rpg_art 1
execute unless block ~ ~ ~ #rpg:arts/pass run return 0
execute if score #mx_t rpg_art matches ..0 run return 0
execute positioned ^ ^ ^1.0 run function rpg:arts/p/ax_h1e/step
