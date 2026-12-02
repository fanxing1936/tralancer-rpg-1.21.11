playsound minecraft:entity.enderman.teleport player @a[distance=..16] ~ ~ ~ 0.6 1.4
effect give @s minecraft:invisibility 2 0 true
effect give @s minecraft:speed 2 1 true
summon minecraft:text_display ^ ^1 ^-1.2 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#3D2B4F"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.25f,2.25f,2.25f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 12
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 19
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
