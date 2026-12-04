execute as @e[type=minecraft:vindicator,tag=rpg.slb,tag=!rpg.slb.preview] run attribute @s minecraft:max_absorption base set 1050
execute as @e[type=minecraft:vindicator,tag=rpg.slb,tag=!rpg.slb.preview] run data merge entity @s {AbsorptionAmount:1050f}
