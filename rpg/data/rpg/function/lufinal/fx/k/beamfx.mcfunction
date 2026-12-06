tp @s ~ ~ ~ ~1.2 ~
execute if entity @s[tag=rpg.luf.cb_core] if predicate rpg:lufinal/every4 run particle minecraft:end_rod ~ ~30 ~ 1.2 28 1.2 0.04 10 force @a[distance=..240]
execute if entity @s[tag=rpg.luf.cb_core] if predicate rpg:lufinal/every4 run particle minecraft:glow ~ ~30 ~ 2 28 2 0.02 6 force @a[distance=..240]
