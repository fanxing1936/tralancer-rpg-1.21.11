execute as @e[type=minecraft:vindicator,tag=rpg.usb] run attribute @s minecraft:max_absorption base set 0
execute as @e[type=minecraft:vindicator,tag=rpg.usb] run data merge entity @s {AbsorptionAmount:0f}
