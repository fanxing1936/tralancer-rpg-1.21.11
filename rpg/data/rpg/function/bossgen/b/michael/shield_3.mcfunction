execute as @e[type=minecraft:vindicator,tag=rpg.mkb,tag=!rpg.mk.preview] run attribute @s minecraft:max_absorption base set 840
execute as @e[type=minecraft:vindicator,tag=rpg.mkb,tag=!rpg.mk.preview] run data merge entity @s {AbsorptionAmount:840f}
