scoreboard players set #on rpg_luf_life 1
# 光链的一节（as 走标，at 它、朝着终点），一直走到离终点 2 格内或 40 节
$summon minecraft:text_display ~ ~ ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:lufinal_fx",color:"$(c)"},background:0,billboard:"center",brightness:{sky:15,block:15},view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.75f,1.75f,1.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 24
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 19
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
scoreboard players add #steps rpg_lufinal 1
tp @s ^ ^ ^1
execute if score #steps rpg_lufinal matches 40.. run return 0
execute if entity @e[type=minecraft:vindicator,tag=rpg.lub,distance=..2.5] run return 0
execute if entity @e[tag=rpg.luf.ctgt,distance=..2.5] run return 0
$execute at @s run function rpg:lufinal/chain/step {c:"$(c)"}
