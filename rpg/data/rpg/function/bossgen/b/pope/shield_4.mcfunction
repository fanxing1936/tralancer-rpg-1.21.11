execute as @e[type=minecraft:vindicator,tag=rpg.pf.boss] run attribute @s minecraft:max_absorption base set 1050
execute as @e[type=minecraft:vindicator,tag=rpg.pf.boss] run data merge entity @s {AbsorptionAmount:1050f}
execute as @e[type=minecraft:vindicator,tag=rpg.pf.heart] run attribute @s minecraft:max_absorption base set 1050
execute as @e[type=minecraft:vindicator,tag=rpg.pf.heart] run data merge entity @s {AbsorptionAmount:1050f}
