execute positioned ~-17.55 ~8.6 ~4.01 run summon minecraft:marker ~ ~ ~ {Tags:["rpg.luf.walker"]}
scoreboard players set #steps rpg_lufinal 0
execute as @e[type=minecraft:marker,tag=rpg.luf.walker] at @s facing entity @e[type=minecraft:vindicator,tag=rpg.lub,limit=1,sort=nearest] eyes run function rpg:lufinal/chain/step {c:"#D97AD9"}
kill @e[type=minecraft:marker,tag=rpg.luf.walker]
