summon minecraft:item ~ ~0.5 ~ {Item:{id:"minecraft:stone",count:1},PickupDelay:20s,Tags:["rpg.art.drop"]}
$item replace entity @e[type=minecraft:item,tag=rpg.art.drop,distance=..2,limit=1] contents from entity @s container.$(n)
$item replace entity @s container.$(n) with minecraft:air
tag @e[type=minecraft:item,tag=rpg.art.drop] remove rpg.art.drop
