# 借权罪约：第 3 柱 亚巴顿 · 终末收割（按 #borrow_pct 结算 + 契约联动）
kill @e[type=minecraft:marker,tag=rpg.lub.savepos]
execute if score #keep_pos rpg_lub matches 1 at @s run summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.savepos"]}
scoreboard players set @s rpg_dm_lord 3
tag @s add rpg.dm.cast
function rpg:taint/ult3
# 契约联动：对签了该柱契约的场内玩家翻出旧债
execute as @e[type=minecraft:player,gamemode=!spectator,gamemode=!creative,distance=..14,scores={rpg_pact=3}] run function rpg:lucifer_boss/borrow/debt_3
tag @s remove rpg.dm.cast
scoreboard players set @s rpg_dm_lord 1
execute if score #keep_pos rpg_lub matches 1 if entity @e[type=minecraft:marker,tag=rpg.lub.savepos] run tp @s @e[type=minecraft:marker,tag=rpg.lub.savepos,limit=1]
kill @e[type=minecraft:marker,tag=rpg.lub.savepos]
tag @e[type=minecraft:vex,tag=rpg.demon.fly,distance=..10] add rpg.lub.fly
