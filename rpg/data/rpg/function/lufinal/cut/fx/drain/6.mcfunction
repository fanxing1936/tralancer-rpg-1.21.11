execute positioned ~-17.55 ~8.6 ~4.01 run summon minecraft:marker ~ ~ ~ {Tags:["rpg.luf.walker"]}
summon minecraft:marker ~ ~14 ~ {Tags:["rpg.luf.ctgt","rpg.luf.ctmp"]}
scoreboard players set #steps rpg_lufinal 0
execute as @e[type=minecraft:marker,tag=rpg.luf.walker] at @s facing entity @e[tag=rpg.luf.ctmp,limit=1] feet run function rpg:lufinal/chain/step {c:"#D97AD9"}
kill @e[type=minecraft:marker,tag=rpg.luf.walker]
kill @e[tag=rpg.luf.ctmp]
execute as @e[tag=rpg.luf.sigil,tag=rpg.luf.pil6] run data modify entity @s text.color set value "#3A3640"
