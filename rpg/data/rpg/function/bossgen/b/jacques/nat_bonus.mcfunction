tag @s remove rpg.bg.unfin.jacques
execute unless score @s rpg_bg_nd_jacques matches 0.. run scoreboard players set @s rpg_bg_nd_jacques -1
execute if score @s rpg_bg_nd_jacques = #day rpg_bg run return 0
scoreboard players operation @s rpg_bg_nd_jacques = #day rpg_bg
loot give @s loot rpg:bossgen/mat/jacques
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
tellraw @s ["",{"text":"〖圣殿〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  自然生成胜利加成：圣殿余烬铁 ×1、货币 ×5。","color":"#9C9A94","bold":false,"italic":false}]
