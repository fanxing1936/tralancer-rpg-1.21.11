execute as @e[tag=rpg.luf.cb_flow,tag=!rpg.luf.grown] run data merge entity @s {start_interpolation:0,interpolation_duration:60,transformation:{translation:[0f,32f,0f],scale:[8.6f,64f,8.6f]}}
tag @e[tag=rpg.luf.cb_flow] add rpg.luf.grown
