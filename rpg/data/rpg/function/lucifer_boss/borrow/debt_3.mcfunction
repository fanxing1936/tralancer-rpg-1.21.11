# 契约联动（as 签了第 3 柱契约的场内玩家）：额外伤害（随 #borrow_pct 缩放）+ 魔化 +8 + 柱主题减益。
scoreboard players add @s rpg_taint 8
execute if score @s rpg_taint matches 101.. run scoreboard players set @s rpg_taint 100
function rpg:lucifer_boss/borrow/dmg {a10:50,t:"minecraft:magic"}
tellraw @s ["",{"text":"〖旧债〗","color":"#8C90A1","bold":true,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"text":"亚巴顿的罪约呼应了你签下的怠惰契约！","color":"#9C9A94","bold":false,"italic":false}]
effect give @s minecraft:weakness 5 1 true
effect give @s minecraft:wither 4 0 true
