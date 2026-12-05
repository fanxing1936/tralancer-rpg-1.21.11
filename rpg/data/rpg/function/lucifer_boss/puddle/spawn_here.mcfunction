execute store result score #np rpg_lub if entity @e[type=minecraft:marker,tag=rpg.lub.puddle]
execute if score #np rpg_lub matches 10.. run return 0
scoreboard players add #pid rpg_lub 1
summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.puddle","rpg.lub.pd_new"]}
scoreboard players operation @e[tag=rpg.lub.pd_new] rpg_lub_id = #pid rpg_lub
scoreboard players set @e[tag=rpg.lub.pd_new] rpg_lub_t 300
execute as @e[tag=rpg.lub.pd_new,limit=1] at @s run function rpg:lucifer_boss/puddle/fx_spawn
tag @e[tag=rpg.lub.pd_new] remove rpg.lub.pd_new
