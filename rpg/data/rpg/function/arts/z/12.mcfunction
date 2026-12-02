function rpg:arts/p/sp_h2_g
particle minecraft:crit ~ ~0.9 ~ 3.2 0.6 3.2 0 16
particle minecraft:enchanted_hit ~ ~0.2 ~ 3.5 0.1 3.5 0 12
playsound minecraft:item.trident.hit player @a[distance=..16] ~ ~ ~ 0.6 1.2
execute positioned ^ ^0.8 ^0.0 run function rpg:arts/p/sp_h2z/go
