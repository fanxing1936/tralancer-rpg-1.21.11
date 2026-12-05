tag @s remove rpg.luf.cutnew
tag @s add rpg.luf.cut
scoreboard players add #pid rpg_lufinal 1
scoreboard players operation @s rpg_luf_pid = #pid rpg_lufinal
summon minecraft:marker ~ ~ ~ {Tags:["rpg.luf.back","rpg.luf.backnew"]}
scoreboard players operation @e[type=minecraft:marker,tag=rpg.luf.backnew] rpg_luf_pid = @s rpg_luf_pid
execute store result entity @e[type=minecraft:marker,tag=rpg.luf.backnew,limit=1] Rotation[0] float 1 run data get entity @s Rotation[0]
tag @e[type=minecraft:marker,tag=rpg.luf.backnew] remove rpg.luf.backnew
tag @s remove rpg.luf.gm_a
tag @s remove rpg.luf.gm_c
execute if entity @s[gamemode=adventure] run tag @s add rpg.luf.gm_a
execute if entity @s[gamemode=creative] run tag @s add rpg.luf.gm_c
gamemode spectator @s
