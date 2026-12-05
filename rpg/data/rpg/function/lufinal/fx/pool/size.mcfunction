scoreboard players set #on rpg_luf_life 1
$execute as @e[tag=rpg.luf.pool] run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{scale:[$(d)f,1f,$(d)f]}}
$execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run summon minecraft:item_display ~ -39.97 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:lufinal_fx/crack_purple","minecraft:custom_model_data":{colors:[11111423]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[$(e)f,1f,$(e)f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 60
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 0
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run playsound minecraft:block.sculk_shrieker.shriek hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 1 0.5
