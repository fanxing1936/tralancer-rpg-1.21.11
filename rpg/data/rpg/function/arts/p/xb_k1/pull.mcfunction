scoreboard players set #rg_ok rpg_art 1
playsound minecraft:block.chain.place player @a[distance=..16] ~ ~ ~ 1 1.2
particle minecraft:crit ~ ~ ~ 0.2 0.2 0.2 0.1 6
summon minecraft:text_display ~ ~ ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#B9A2FF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3f,3f,3f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 15
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute if score #rg_ok rpg_art matches 1 facing entity @a[tag=rpg.art.me,limit=1] feet positioned ^ ^ ^1.5 if block ~ ~ ~ #rpg:arts/pass if block ~ ~1 ~ #rpg:arts/pass run function rpg:arts/p/xb_k1/tp
execute if score #rg_ok rpg_art matches 1 facing entity @a[tag=rpg.art.me,limit=1] feet positioned ^ ^1 ^1.5 if block ~ ~ ~ #rpg:arts/pass if block ~ ~1 ~ #rpg:arts/pass run function rpg:arts/p/xb_k1/tp
execute if score #rg_ok rpg_art matches 1 facing entity @a[tag=rpg.art.me,limit=1] feet positioned ^ ^ ^2.5 if block ~ ~ ~ #rpg:arts/pass if block ~ ~1 ~ #rpg:arts/pass run function rpg:arts/p/xb_k1/tp
execute if score #rg_ok rpg_art matches 1 facing entity @a[tag=rpg.art.me,limit=1] feet positioned ^ ^1 ^2.5 if block ~ ~ ~ #rpg:arts/pass if block ~ ~1 ~ #rpg:arts/pass run function rpg:arts/p/xb_k1/tp
execute if score #rg_ok rpg_art matches 1 facing entity @a[tag=rpg.art.me,limit=1] feet positioned ^ ^ ^3.5 if block ~ ~ ~ #rpg:arts/pass if block ~ ~1 ~ #rpg:arts/pass run function rpg:arts/p/xb_k1/tp
