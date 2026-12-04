tag @s remove rpg.bg.unfin.lucifer
execute unless score @s rpg_bg_nd_lucifer matches 0.. run scoreboard players set @s rpg_bg_nd_lucifer -1
execute if score @s rpg_bg_nd_lucifer = #day rpg_bg run return 0
scoreboard players operation @s rpg_bg_nd_lucifer = #day rpg_bg
loot give @s loot rpg:bossgen/mat/lucifer
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
tellraw @s ["",{"text":"〖撒旦出坑〗","color":"#5FD68C","bold":true,"italic":false},{"text":"  自然生成胜利加成：晨星余烬核 ×1、货币 ×10。","color":"#9C9A94","bold":false,"italic":false}]
