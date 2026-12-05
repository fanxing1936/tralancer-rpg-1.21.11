scoreboard players set #on rpg_luf_life 1
# 侵染蔓延（as/at BOSS，宏 r）：6 秒外扩到半径 r
kill @e[tag=rpg.luf.corr]
$data modify storage rpg:lufinal m set value {d:$(r)}
execute store result score #d rpg_lufinal run data get storage rpg:lufinal m.d 2
execute store result storage rpg:lufinal m.d int 1 run scoreboard players get #d rpg_lufinal
summon minecraft:item_display ~ -39.96 ~ {Tags:["rpg.luf.fx","rpg.luf.fxnew","rpg.luf.corr"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:lufinal_fx/corrupt_ground","minecraft:custom_model_data":{colors:[8070172]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:4f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.0f,1f,1.0f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_life 600
scoreboard players set @e[tag=rpg.luf.fxnew] rpg_luf_kd 0
tag @e[tag=rpg.luf.fxnew] remove rpg.luf.fxnew
function rpg:lufinal/fx/corrupt/grow with storage rpg:lufinal m
playsound minecraft:block.sculk.spread hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 2 0.5
