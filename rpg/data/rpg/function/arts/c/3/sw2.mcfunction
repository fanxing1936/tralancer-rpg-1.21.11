summon minecraft:text_display ^ ^1.3 ^2.4 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#E8F4FF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3f,3f,3f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 24
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
summon minecraft:text_display ^ ^1.3 ^2.4 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#E8F4FF"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0.7071f,0.7071f],scale:[3f,3f,3f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 24
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
summon minecraft:text_display ^ ^1.2 ^1.6 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#FFF6DC"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,2f,2f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 25
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
playsound minecraft:entity.player.attack.strong player @a[distance=..16] ~ ~ ~ 1 0.6
execute at @a[tag=rpg.art.me,limit=1] run summon minecraft:text_display ^ ^1.2 ^2.2 {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#FF7A2E"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3.75f,3.75f,3.75f],right_rotation:[0f,0f,0f,1f]}}
execute at @a[tag=rpg.art.me,limit=1] run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
execute at @a[tag=rpg.art.me,limit=1] run scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 24
execute at @a[tag=rpg.art.me,limit=1] run tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute positioned ^ ^1 ^1.6 run function rpg:arts/p/ax_s2/go
