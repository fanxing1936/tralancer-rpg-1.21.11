# 二阶段罪果：第 3 柱 亚巴顿 · 深渊之口（at 落点，as BOSS，按 #borrow_pct 结算）
kill @e[type=minecraft:marker,tag=rpg.lub.savepos]
execute at @s run summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.savepos"]}
scoreboard players set @s rpg_dm_lord 3
tag @s add rpg.dm.cast
function rpg:taint/sk3_3
tag @s remove rpg.dm.cast
scoreboard players set @s rpg_dm_lord 1
execute if entity @e[type=minecraft:marker,tag=rpg.lub.savepos] run tp @s @e[type=minecraft:marker,tag=rpg.lub.savepos,limit=1]
kill @e[type=minecraft:marker,tag=rpg.lub.savepos]
tag @e[type=minecraft:vex,tag=rpg.demon.fly,distance=..8] add rpg.lub.fly
