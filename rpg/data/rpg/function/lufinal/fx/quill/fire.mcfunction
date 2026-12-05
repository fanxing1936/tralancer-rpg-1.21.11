scoreboard players set #on rpg_luf_life 1
# 毒刺藤朝 (x,y,z) 射一根毒刺（as/at 藤，宏）
execute positioned ~ ~1.4 ~ run summon minecraft:text_display ~ ~ ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.dartnew"],text:{text:"",font:"rpg:lufinal_fx",color:"#7BC24A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.25f,1.25f,1.25f],right_rotation:[0f,0f,0f,1f]}}
execute positioned ~ ~1.4 ~ run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 20
execute positioned ~ ~1.4 ~ run scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 16
execute positioned ~ ~1.4 ~ run tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
$execute as @e[tag=rpg.luf.dartnew] at @s run tp @s ~ ~ ~ facing $(x) $(y) $(z)
tag @e[tag=rpg.luf.dartnew] remove rpg.luf.dartnew
playsound minecraft:entity.arrow.shoot hostile @a[distance=..48] ~ ~ ~ 1 1.4
