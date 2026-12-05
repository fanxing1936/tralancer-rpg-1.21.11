summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.fdrop"]}
execute as @e[type=minecraft:marker,tag=rpg.lub.fdrop,limit=1] at @s run function rpg:lucifer_boss/p2/fruit/drop_half_go_5
kill @e[type=minecraft:marker,tag=rpg.lub.fdrop]
