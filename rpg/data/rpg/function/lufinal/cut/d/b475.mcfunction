execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run particle minecraft:dust{color:[0.66,0.55,1.00],scale:2.4} ~ ~4 ~ 3 3 3 0.05 30 force @a[tag=rpg.luf.cut]
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run particle minecraft:reverse_portal ~ ~4 ~ 2 3 2 0.3 30 force @a[tag=rpg.luf.cut]
