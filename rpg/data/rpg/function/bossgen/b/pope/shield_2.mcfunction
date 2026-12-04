execute as @e[type=minecraft:vindicator,tag=rpg.pf.boss] run attribute @s minecraft:max_absorption base set 350
execute as @e[type=minecraft:vindicator,tag=rpg.pf.boss] run data merge entity @s {AbsorptionAmount:350f}
execute as @e[type=minecraft:vindicator,tag=rpg.pf.heart] run attribute @s minecraft:max_absorption base set 350
execute as @e[type=minecraft:vindicator,tag=rpg.pf.heart] run data merge entity @s {AbsorptionAmount:350f}
