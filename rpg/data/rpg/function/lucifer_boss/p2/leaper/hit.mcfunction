function rpg:lucifer_boss/hit/deal {a:10,t:"minecraft:mob_attack"}
effect give @s minecraft:levitation 1 1 true
execute facing entity @e[tag=rpg.lub.leap,limit=1,sort=nearest] feet if block ^ ^ ^-2.5 #minecraft:replaceable if block ^ ^1 ^-2.5 #minecraft:replaceable run tp @s ^ ^ ^-2.5
