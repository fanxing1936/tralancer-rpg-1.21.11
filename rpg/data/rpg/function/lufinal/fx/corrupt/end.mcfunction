# 侵染退去
execute as @e[tag=rpg.luf.corr] run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{scale:[0.05f,1f,0.05f]}}
scoreboard players set @e[tag=rpg.luf.corr] rpg_luf_life 22
