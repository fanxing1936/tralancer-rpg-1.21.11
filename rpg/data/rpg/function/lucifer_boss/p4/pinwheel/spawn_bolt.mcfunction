# 严格守住能量弹上限 <= 48 颗
execute store result score #nb rpg_lub if entity @e[tag=rpg.lub.bolt]
execute if score #nb rpg_lub matches 48.. run return 0
summon minecraft:item_display ~ ~ ~ {Tags:["rpg.lub.bolt","rpg.lub.bt_new"],item:{id:"minecraft:amethyst_shard",count:1},brightness:{sky:15,block:15},teleport_duration:1,view_range:2f,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.5f,0.5f,0.5f]}}
execute as @e[tag=rpg.lub.bt_new,limit=1] run tp @s ~ ~ ~ ~ 0
scoreboard players set @e[tag=rpg.lub.bt_new] rpg_lub_t 32
tag @e[tag=rpg.lub.bt_new] remove rpg.lub.bt_new
