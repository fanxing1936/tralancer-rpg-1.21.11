scoreboard players set #on rpg_luf_life 1
# 米迦勒虚影第 3 次出手（as/at 他）
function rpg:michael_spirit/anim/enter/slash1
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run summon minecraft:text_display ~ ~3 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#FFD85A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[7.5f,7.5f,7.5f],right_rotation:[0f,0f,0f,1f]}}
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 8
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 13
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run summon minecraft:text_display ~ ~3 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#FFF2A8"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[7.5f,7.5f,7.5f],right_rotation:[0f,0f,0f,1f]}}
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 4
execute at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
playsound minecraft:item.trident.thunder hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 1.5 1.2
data modify storage rpg:lufinal michael set value {n:3}
function #rpg:lufinal/michael_hit
