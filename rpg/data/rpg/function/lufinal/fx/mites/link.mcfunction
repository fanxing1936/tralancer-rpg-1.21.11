scoreboard players set #on rpg_luf_life 1
# 末影螨盛宴：一条紫链把这只螨拖回（as/at 螨）
summon minecraft:marker ~ ~0.3 ~ {Tags:["rpg.luf.walker"]}
scoreboard players set #steps rpg_lufinal 0
execute as @e[type=minecraft:marker,tag=rpg.luf.walker] at @s facing entity @e[type=minecraft:vindicator,tag=rpg.lub,limit=1,sort=nearest] eyes run function rpg:lufinal/chain/step {c:"#E070FF"}
kill @e[type=minecraft:marker,tag=rpg.luf.walker]
