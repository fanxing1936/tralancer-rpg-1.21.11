execute unless entity @e[type=minecraft:marker,tag=rpg.pl.cm] run return 0
execute at @e[type=minecraft:marker,tag=rpg.pl.cm,limit=1] run function rpg:royal_guard/summon
execute at @e[type=minecraft:marker,tag=rpg.pl.cm,limit=1] as @e[tag=rpg.rg,distance=..6,limit=1,sort=nearest] run function rpg:pl/cherub/make
execute at @e[type=minecraft:marker,tag=rpg.pl.cm,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]
kill @e[type=minecraft:marker,tag=rpg.pl.cm]
