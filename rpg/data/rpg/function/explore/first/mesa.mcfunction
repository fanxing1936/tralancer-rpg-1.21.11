# 初见：平顶山沙漠
tag @s add rpg.xb.mesa
scoreboard players add @s rpg_xb_n 1
scoreboard players set @s rpg_x_cd 12
title @s times 15 70 25
title @s title ["",{"text":"平顶山沙漠","color":"#E6DFCF","bold":true,"italic":false}]
title @s subtitle ["",{"text":"初见 · ","color":"#C9A646","bold":true,"italic":false},{"text":"危险 III","color":"#FFA15C","bold":true,"italic":false},{"text":" · 建议第 4 阶  ","color":"#9C9A94","bold":false,"italic":false},{"text":"𝔐𝔢𝔰𝔞 𝔙𝔞𝔩𝔩𝔢𝔶","color":"#8F7430","bold":false,"italic":false}]
tellraw @s ["",{"text":"　「平顶的山像被一刀削过，那是神陨那天留下的。」","color":"#797979","bold":false,"italic":true,"hover_event":{"action":"show_text","value":{"text":"The flat-topped hills look cut by a single blade, a scar from the day God fell.","color":"#8F7430","bold":false,"italic":false}}}]
playsound minecraft:block.amethyst_block.resonate ambient @s ~ ~ ~ 1 0.7
playsound minecraft:block.note_block.chime ambient @s ~ ~ ~ 0.8 0.84
playsound minecraft:block.note_block.chime ambient @s ~ ~ ~ 0.6 1.12
playsound minecraft:block.note_block.bell ambient @s ~ ~ ~ 0.5 0.63
playsound rpg:vo.town.ex09 voice @s ~ ~ ~ 1 1
scoreboard players add @s rpg_x_pt 30
scoreboard players add @s rpg_ex_xp 30
function rpg:explore/milestone
function rpg:events/bt/explore
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:forge/item/soul
loot give @s loot rpg:forge/item/soul
loot give @s loot rpg:forge/item/soul
tellraw @s ["",{"text":"〖见闻录〗","color":"#C9A646","bold":true,"italic":false},{"text":"  平顶山沙漠 记入见闻录　阅历 +30　探索点 +30","color":"#9C9A94","bold":false,"italic":false}]
execute if score @s rpg_xb_n matches 20.. run function rpg:quest/title/get_traveler
execute if score @s rpg_xb_n matches 5.. run function rpg:guide/done/biomes
