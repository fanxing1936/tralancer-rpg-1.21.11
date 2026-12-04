tag @s remove rpg.bg.unfin.michael
execute unless score @s rpg_bg_nd_michael matches 0.. run scoreboard players set @s rpg_bg_nd_michael -1
execute if score @s rpg_bg_nd_michael = #day rpg_bg run return 0
scoreboard players operation @s rpg_bg_nd_michael = #day rpg_bg
loot give @s loot rpg:bossgen/mat/michael
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
tellraw @s ["",{"text":"〖天使长〗","color":"#FFF2A8","bold":true,"italic":false},{"text":"  自然生成胜利加成：炽天羽骨 ×1、货币 ×8。","color":"#9C9A94","bold":false,"italic":false}]
