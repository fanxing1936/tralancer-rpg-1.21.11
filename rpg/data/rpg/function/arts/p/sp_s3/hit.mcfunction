tag @s add rpg.art.hit
summon minecraft:text_display ~ ~1 ~ {Tags:["rpg.art.fx","rpg.art.fxnew"],text:{text:"",font:"rpg:arts_fx",color:"#FFF6DC"},background:0,billboard:"center",brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2f,2f,2f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fl 8
scoreboard players set @e[tag=rpg.art.fxnew] rpg_art_fk 15
tag @e[tag=rpg.art.fxnew] remove rpg.art.fxnew
execute if entity @s[tag=rpg.art.stun] run tag @s add rpg.art.rg_pin
execute if entity @s[nbt={active_effects:[{id:"minecraft:slowness",amplifier:6b}]}] run tag @s add rpg.art.rg_pin
execute if entity @s[tag=rpg.art.rg_pin] run function rpg:arts/p/sp_s3_p
execute if entity @s[tag=!rpg.art.rg_pin] run function rpg:arts/p/sp_s3_n
execute if entity @s[tag=rpg.art.rg_pin] run particle minecraft:crit ~ ~1.4 ~ 0.02 0.7 0.02 0 8
execute if entity @s[tag=rpg.art.rg_pin] run function rpg:arts/p/sp_s3_g
execute if entity @s[tag=rpg.art.rg_pin] run effect give @s minecraft:slowness 2 6 true
execute if entity @s[tag=rpg.art.rg_pin] run effect give @s minecraft:weakness 2 1 true
execute if entity @s[tag=rpg.art.rg_pin] run tag @s add rpg.art.stun
execute if entity @s[tag=!rpg.art.rg_pin] run effect give @s minecraft:slowness 1 1 true
tag @s remove rpg.art.rg_pin
