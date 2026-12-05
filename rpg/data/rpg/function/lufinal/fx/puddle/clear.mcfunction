# 虚空斑消失（宏 id）
$execute as @e[tag=rpg.luf.pd$(id)] run data merge entity @s {start_interpolation:0,interpolation_duration:10,transformation:{scale:[0.05f,1f,0.05f]}}
$scoreboard players set @e[tag=rpg.luf.pd$(id)] rpg_luf_life 12
