execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[tag=rpg.luf.phantom] ~-40.48 ~0.00 ~-28.37 125.025 0
execute as @e[tag=rpg.luf.rift_sky] run data merge entity @s {start_interpolation:0,interpolation_duration:30,transformation:{scale:[0.01f,30f,0.01f]}}
