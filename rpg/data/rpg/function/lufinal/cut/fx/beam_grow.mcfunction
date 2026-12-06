$execute as @e[tag=rpg.luf.cb_core,tag=!rpg.luf.grown] run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{translation:[0f,$(hh)f,0f],scale:[2.5f,$(h)f,2.5f]}}
$execute as @e[tag=rpg.luf.cb_main,tag=!rpg.luf.grown] run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{translation:[0f,$(hh)f,0f],scale:[8f,$(h)f,8f]}}
$execute as @e[tag=rpg.luf.cb_halo,tag=!rpg.luf.grown] run data merge entity @s {start_interpolation:0,interpolation_duration:24,transformation:{translation:[0f,$(hh)f,0f],scale:[16f,$(h)f,16f]}}
tag @e[tag=rpg.luf.cb] add rpg.luf.grown
