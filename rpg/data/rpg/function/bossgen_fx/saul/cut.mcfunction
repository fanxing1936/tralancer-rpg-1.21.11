scoreboard players set #on rpg_bg_life 1
playsound minecraft:entity.player.attack.sweep hostile @a[distance=..32] ~ ~ ~ 0.9 1.5
particle minecraft:sweep_attack ~ ~ ~ 0 0 0 0 1
execute if score #ph rpg_bg_life matches 3.. run summon minecraft:text_display ~ ~ ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#8C96A2"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3.25f,3.25f,3.25f],right_rotation:[0f,0f,0f,1f]}}
execute if score #ph rpg_bg_life matches 3.. run scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 8
execute if score #ph rpg_bg_life matches 3.. run scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 13
execute if score #ph rpg_bg_life matches 3.. run tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
