execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run particle minecraft:dust{color:[0.66,0.55,1.00],scale:2.4} ~ ~4 ~ 3 3 3 0.05 30 force @a[tag=rpg.luf.cut]
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run particle minecraft:reverse_portal ~ ~4 ~ 2 3 2 0.3 30 force @a[tag=rpg.luf.cut]
execute as @e[tag=rpg.luf.pool] run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{scale:[0.05f,1f,0.05f]}}
kill @e[tag=rpg.luf.tol]
execute as @e[tag=rpg.luf.esc] run function rpg:lufinal/cut/kill_actor
