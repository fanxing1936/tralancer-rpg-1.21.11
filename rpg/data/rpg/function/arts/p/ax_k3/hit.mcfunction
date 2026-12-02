tag @s add rpg.art.hit
summon minecraft:text_display ~ ~1 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#FFF6DC"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,2f,2f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 15
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
scoreboard players operation #d rpg_art = #base rpg_art
scoreboard players set #m rpg_art 30
scoreboard players operation #d rpg_art *= #m rpg_art
scoreboard players operation #d rpg_art /= #100 rpg_art
scoreboard players operation #m rpg_art = #cb rpg_art
scoreboard players add #m rpg_art 100
scoreboard players operation #d rpg_art *= #m rpg_art
scoreboard players operation #d rpg_art /= #100 rpg_art
function rpg:arts/hit
execute if entity @a[tag=rpg.art.me,scores={rpg_art_cls=1..5},limit=1] run function rpg:arts/impact
particle minecraft:crit ~ ~1 ~ 0.3 0.4 0.3 0.1 8
summon minecraft:text_display ~ ~1 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:michael_vfx",color:"#FF7A2E"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.75f,1.75f,1.75f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 15
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute positioned as @a[tag=rpg.art.me,limit=1] rotated as @a[tag=rpg.art.me,limit=1] rotated ~ 0 positioned ^ ^ ^1.5 if block ~ ~ ~ #rpg:arts/pass run tp @s ~ ~ ~
effect give @s minecraft:slowness 3 2 true
tag @s add rpg.art.stun
