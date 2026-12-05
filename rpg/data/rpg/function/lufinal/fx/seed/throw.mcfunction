scoreboard players set #on rpg_luf_life 1
# 腐化种子撒向 (x,z)（as/at BOSS，宏）
execute positioned ~ ~6 ~ run summon minecraft:text_display ~ ~ ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.dartnew"],text:{text:"",font:"rpg:lufinal_fx",color:"#4E7A2A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.5f,1.5f,1.5f],right_rotation:[0f,0f,0f,1f]}}
execute positioned ~ ~6 ~ run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 30
execute positioned ~ ~6 ~ run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 15
execute positioned ~ ~6 ~ run tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$execute as @e[tag=rpg.luf.dartnew] at @s run tp @s ~ ~ ~ facing $(x) -39.8 $(z)
tag @e[tag=rpg.luf.dartnew] remove rpg.luf.dartnew
playsound minecraft:entity.llama.spit hostile @a[distance=..64] ~ ~ ~ 1 0.6
