execute as @e[type=minecraft:vindicator,tag=rpg.slb,tag=!rpg.slb.preview] run attribute @s minecraft:max_absorption base set 350
execute as @e[type=minecraft:vindicator,tag=rpg.slb,tag=!rpg.slb.preview] run data merge entity @s {AbsorptionAmount:350f}
