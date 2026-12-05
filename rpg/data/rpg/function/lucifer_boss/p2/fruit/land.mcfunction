kill @e[tag=rpg.lub.fruit_hit]
execute unless entity @e[type=minecraft:marker,tag=rpg.lub.fdrop] at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] positioned ~4 ~ ~ run summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.fdrop"]}
execute as @e[type=minecraft:marker,tag=rpg.lub.fdrop,limit=1] at @s run function rpg:lucifer_boss/p2/fruit/land_at
kill @e[type=minecraft:marker,tag=rpg.lub.fdrop]
scoreboard players set #ripe_lord rpg_lub 0
scoreboard players set #ripe_t rpg_lub 0
scoreboard players set #fruit_t rpg_lub 500
execute if score #fbag rpg_lub matches ..0 run function rpg:lucifer_boss/p2/fruit/regrow
