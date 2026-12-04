execute as @e[type=minecraft:vindicator,tag=rpg.lub] run attribute @s minecraft:max_absorption base set 0
execute as @e[type=minecraft:vindicator,tag=rpg.lub] run data merge entity @s {AbsorptionAmount:0f}
