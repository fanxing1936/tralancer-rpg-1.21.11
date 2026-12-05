scoreboard players set #on rpg_luf_life 1
# 米迦勒虚影第 1 次出手（as/at 他）
function rpg:michael_spirit/anim/enter/sweep
summon minecraft:text_display ~ ~3 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:lufinal_fx",color:"#FFD85A"},background:0,billboard:"vertical",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[12.5f,12.5f,12.5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 40
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 20
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
summon minecraft:item_display ~ -39.92 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/hexagram","minecraft:custom_model_data":{colors:[16767066]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[12.0f,1f,12.0f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 100
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 24
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
playsound minecraft:item.trident.thunder hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 1.5 1.2
data modify storage rpg:lufinal michael set value {n:1}
function #rpg:lufinal/michael_hit
