tag @s remove rpg.bg.unfin.saul
execute unless score @s rpg_bg_nd_saul matches 0.. run scoreboard players set @s rpg_bg_nd_saul -1
execute if score @s rpg_bg_nd_saul = #day rpg_bg run return 0
scoreboard players operation @s rpg_bg_nd_saul = #day rpg_bg
loot give @s loot rpg:bossgen/mat/saul
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
tellraw @s ["",{"text":"〖扫罗〗","color":"#E6DFCF","bold":true,"italic":false},{"text":"  自然生成胜利加成：千刃碎片 ×1、货币 ×4。","color":"#9C9A94","bold":false,"italic":false}]
