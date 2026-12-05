scoreboard players set #ff rpg_lub 0
execute as @e[tag=rpg.luf.fruit] if score @s rpg_luf_lord = #ripe_lord rpg_lub at @s run function rpg:lucifer_boss/p2/fruit/tp_hit
execute if score #ff rpg_lub matches 0 at @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] positioned ~2.5 ~3.5 ~ run tp @s ~ ~ ~
