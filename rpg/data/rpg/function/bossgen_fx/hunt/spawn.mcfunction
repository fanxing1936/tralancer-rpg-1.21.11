scoreboard players set #on rpg_bg_life 1
summon minecraft:text_display ~ ~ ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#FFD85A"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,2.1f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,0.01f,2f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 16
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 8
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
summon minecraft:item_display ~ ~0.05 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/sigil","minecraft:custom_model_data":{colors:[16767066]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[6f,1f,6f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 24
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 16
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
playsound minecraft:item.trident.return hostile @a[distance=..48] ~ ~ ~ 1 0.7
function rpg:bossgen_fx/generic/spawn
