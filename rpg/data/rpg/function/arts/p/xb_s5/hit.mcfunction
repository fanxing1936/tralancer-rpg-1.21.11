tag @s add rpg.art.hit
summon minecraft:text_display ~ ~1 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#FFF6DC"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,2f,2f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 15
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute if entity @a[tag=rpg.art.me,limit=1,distance=..10] run function rpg:arts/p/xb_s5_1
execute if entity @a[tag=rpg.art.me,limit=1,distance=10.001..20] run function rpg:arts/p/xb_s5_2
execute if entity @a[tag=rpg.art.me,limit=1,distance=20.001..] run function rpg:arts/p/xb_s5_3
execute if entity @a[tag=rpg.art.me,limit=1,distance=20.001..] run particle minecraft:crit ~ ~1 ~ 0.3 0.4 0.3 0.2 10
execute if entity @a[tag=rpg.art.me,limit=1,distance=10.001..] run function rpg:arts/p/xb_s5_g
playsound minecraft:item.trident.hit player @a[distance=..16] ~ ~ ~ 0.7 1.6
scoreboard players set #stop rpg_art 1
