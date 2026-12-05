execute positioned ~-14.07 ~8.6 ~-11.22 run summon minecraft:marker ~ ~ ~ {Tags:["rpg.luf.walker"]}
summon minecraft:marker ~ ~14 ~ {Tags:["rpg.luf.ctgt","rpg.luf.ctmp"]}
scoreboard players set #steps rpg_lufinal 0
execute as @e[type=minecraft:marker,tag=rpg.luf.walker] at @s facing entity @e[tag=rpg.luf.ctmp,limit=1] feet run function rpg:lufinal/chain/step {c:"#E6A23C"}
kill @e[type=minecraft:marker,tag=rpg.luf.walker]
kill @e[tag=rpg.luf.ctmp]
execute as @e[tag=rpg.luf.sigil,tag=rpg.luf.pil7] run data modify entity @s text.color set value "#3A3640"
