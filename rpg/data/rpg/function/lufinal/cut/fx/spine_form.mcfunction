scoreboard players set #on rpg_luf_life 1
kill @e[tag=rpg.luf.spine]
summon minecraft:item_display ~ ~34 ~-1 {Tags:["rpg.luf.fx","rpg.luf.spine"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:michael_boss/spine"}},item_display:"none",teleport_duration:1,interpolation_duration:10,view_range:16f,brightness:{sky:15,block:15},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,-0.9239f,0.3827f],scale:[0.01f,0.01f,0.01f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.luf.spine] rpg_luf_life 1600
scoreboard players set @e[tag=rpg.luf.spine] rpg_luf_kd 0
execute as @e[tag=rpg.luf.spine] run data merge entity @s {start_interpolation:0,interpolation_duration:40,transformation:{scale:[24f,24f,24f]}}
particle minecraft:end_rod ~ ~34 ~ 2 8 2 0.05 120 force @a[distance=..240]
