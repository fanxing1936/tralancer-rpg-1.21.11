execute as @e[type=minecraft:vindicator,tag=rpg.mkb,tag=!rpg.mk.preview] run attribute @s minecraft:max_absorption base set 420
execute as @e[type=minecraft:vindicator,tag=rpg.mkb,tag=!rpg.mk.preview] run data merge entity @s {AbsorptionAmount:420f}
