scoreboard players set #on rpg_luf_life 1
# 王座碎成金色碎片（as/at BOSS）
kill @e[tag=rpg.luf.throne]
summon minecraft:text_display ~ ~3 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#FFD85A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[7.5f,7.5f,7.5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 16
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 4
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
summon minecraft:text_display ~ ~4 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],text:{text:"",font:"rpg:usurper_fx",color:"#FFD85A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[5f,5f,5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 8
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 10
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
particle minecraft:block{block_state:"minecraft:gold_block"} ~ ~3 ~ 1.5 2 1.5 0.2 80 force @a[distance=..96]
particle minecraft:dust{color:[1.00,0.85,0.35],scale:1.8} ~ ~3 ~ 1.5 2 1.5 0.1 40 force @a[distance=..96]
playsound minecraft:block.glass.break hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 2 0.6
playsound minecraft:entity.zombie.break_wooden_door hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 1 0.7
