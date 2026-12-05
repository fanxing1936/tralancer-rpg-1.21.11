kill @e[type=minecraft:marker,tag=rpg.lub.fdrop]
execute if entity @e[tag=rpg.unit.f,distance=..50] at @e[tag=rpg.unit.f,distance=..50,limit=1,sort=random] run summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.fdrop"]}
execute unless entity @e[type=minecraft:marker,tag=rpg.lub.fdrop] at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] positioned ~5 ~ ~ run summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.fdrop"]}
execute as @e[type=minecraft:marker,tag=rpg.lub.fdrop,limit=1] at @s run function rpg:lucifer_boss/p2/fruit/warn_drop
