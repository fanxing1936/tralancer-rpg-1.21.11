# 初见：诡异高原
tag @s add rpg.xb.warped
scoreboard players add @s rpg_xb_n 1
scoreboard players set @s rpg_x_cd 12
title @s times 15 70 25
title @s title ["",{"text":"诡异高原","color":"#E6DFCF","bold":true,"italic":false}]
title @s subtitle ["",{"text":"初见 · ","color":"#C9A646","bold":true,"italic":false},{"text":"危险 IV","color":"#FF6B5E","bold":true,"italic":false},{"text":" · 建议第 5 阶  ","color":"#9C9A94","bold":false,"italic":false},{"text":"𝔚𝔞𝔯𝔭𝔢𝔡 𝔓𝔩𝔞𝔱𝔢𝔞𝔲","color":"#8F7430","bold":false,"italic":false}]
tellraw @s ["",{"text":"　「高原上的颜色不对。这里的东西在等人犯错。」","color":"#797979","bold":false,"italic":true,"hover_event":{"action":"show_text","value":{"text":"The colours on this plateau are wrong. Things here wait for you to make a mistake.","color":"#8F7430","bold":false,"italic":false}}}]
playsound minecraft:block.amethyst_block.resonate ambient @s ~ ~ ~ 1 0.7
playsound minecraft:block.note_block.chime ambient @s ~ ~ ~ 0.8 0.84
playsound minecraft:block.note_block.chime ambient @s ~ ~ ~ 0.6 1.12
playsound minecraft:block.note_block.bell ambient @s ~ ~ ~ 0.5 0.63
playsound rpg:vo.town.ex13 voice @s ~ ~ ~ 1 1
scoreboard players add @s rpg_x_pt 40
scoreboard players add @s rpg_ex_xp 40
function rpg:explore/milestone
function rpg:events/bt/explore
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:world/currency
loot give @s loot rpg:forge/item/soul
loot give @s loot rpg:forge/item/soul
loot give @s loot rpg:forge/item/soul
loot give @s loot rpg:forge/item/soul
tellraw @s ["",{"text":"〖见闻录〗","color":"#C9A646","bold":true,"italic":false},{"text":"  诡异高原 记入见闻录　阅历 +40　探索点 +40","color":"#9C9A94","bold":false,"italic":false}]
execute if score @s rpg_xb_n matches 20.. run function rpg:quest/title/get_traveler
execute if score @s rpg_xb_n matches 5.. run function rpg:guide/done/biomes
