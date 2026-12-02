playsound minecraft:entity.player.attack.strong player @a[distance=..16] ~ ~ ~ 0.9 1.5
playsound minecraft:entity.player.hurt_sweet_berry_bush player @a[distance=..16] ~ ~ ~ 0.6 1.2
execute at @a[tag=rpg.art.me,limit=1] run summon minecraft:text_display ^ ^0.5 ^2 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#D8364A"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.75f,2.75f,2.75f],right_rotation:[0f,0f,0f,1f]}}
execute at @a[tag=rpg.art.me,limit=1] run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
execute at @a[tag=rpg.art.me,limit=1] run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 24
execute at @a[tag=rpg.art.me,limit=1] run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute positioned ^ ^0.5 ^1.6 run function rpg:arts/p/dg_k3/go
