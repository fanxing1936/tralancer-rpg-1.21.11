tag @s remove rpg.bg.unfin.pope
execute unless score @s rpg_bg_nd_pope matches 0.. run scoreboard players set @s rpg_bg_nd_pope -1
execute if score @s rpg_bg_nd_pope = #day rpg_bg run return 0
scoreboard players operation @s rpg_bg_nd_pope = #day rpg_bg
loot give @s loot rpg:bossgen/mat/pope
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
tellraw @s ["",{"text":"〖教廷〗","color":"#FFD85A","bold":true,"italic":false},{"text":"  自然生成胜利加成：圣座残金 ×1、货币 ×6。","color":"#9C9A94","bold":false,"italic":false}]
