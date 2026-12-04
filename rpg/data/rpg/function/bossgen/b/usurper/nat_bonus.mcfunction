tag @s remove rpg.bg.unfin.usurper
execute unless score @s rpg_bg_nd_usurper matches 0.. run scoreboard players set @s rpg_bg_nd_usurper -1
execute if score @s rpg_bg_nd_usurper = #day rpg_bg run return 0
scoreboard players operation @s rpg_bg_nd_usurper = #day rpg_bg
loot give @s loot rpg:bossgen/mat/usurper
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
tellraw @s ["",{"text":"〖篡夺者〗","color":"#D596F2","bold":true,"italic":false},{"text":"  自然生成胜利加成：所罗门秘银 ×1、货币 ×6。","color":"#9C9A94","bold":false,"italic":false}]
