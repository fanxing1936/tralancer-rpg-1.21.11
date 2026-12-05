scoreboard players set #on rpg_luf_life 1
# 抛出一颗虚空弹落向 (x,z)（as/at BOSS，宏）
execute positioned ~ ~7 ~ run summon minecraft:text_display ~ ~ ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.dartnew"],text:{text:"",font:"rpg:lufinal_fx",color:"#E070FF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.5f,2.5f,2.5f],right_rotation:[0f,0f,0f,1f]}}
execute positioned ~ ~7 ~ run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 40
execute positioned ~ ~7 ~ run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 15
execute positioned ~ ~7 ~ run tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$execute as @e[tag=rpg.luf.dartnew] at @s run tp @s ~ ~ ~ facing $(x) -39.7 $(z)
tag @e[tag=rpg.luf.dartnew] remove rpg.luf.dartnew
playsound minecraft:entity.shulker.shoot hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 1.5 0.5
