execute as @a[tag=rpg.art.me,limit=1] at @s positioned ^ ^1 ^1.4 run particle minecraft:sweep_attack ~ ~ ~ 0.3 0.2 0.3 0 1
execute as @a[tag=rpg.art.me,limit=1] at @s run playsound minecraft:entity.player.attack.sweep player @a[distance=..16] ~ ~ ~ 0.8 1.8
execute at @a[tag=rpg.art.me,limit=1] run summon minecraft:text_display ^ ^1.2 ^2 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#D8364A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.25f,2.25f,2.25f],right_rotation:[0f,0f,0f,1f]}}
execute at @a[tag=rpg.art.me,limit=1] run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
execute at @a[tag=rpg.art.me,limit=1] run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 24
execute at @a[tag=rpg.art.me,limit=1] run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
