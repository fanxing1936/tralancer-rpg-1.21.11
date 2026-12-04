# 初见：红枫林
tag @s add rpg.xb.maple
scoreboard players add @s rpg_xb_n 1
scoreboard players set @s rpg_x_cd 12
title @s times 15 70 25
title @s title ["",{"text":"红枫林","color":"#E6DFCF","bold":true,"italic":false}]
title @s subtitle ["",{"text":"初见 · ","color":"#C9A646","bold":true,"italic":false},{"text":"危险 I","color":"#70DB70","bold":true,"italic":false},{"text":" · 新手也能走  ","color":"#9C9A94","bold":false,"italic":false},{"text":"ℜ𝔢𝔡 𝔐𝔞𝔭𝔩𝔢 𝔚𝔬𝔬𝔡","color":"#8F7430","bold":false,"italic":false}]
tellraw @s ["",{"text":"　「枫叶红得像余烬，整片林子都在烧，却什么也没有烧尽。」","color":"#797979","bold":false,"italic":true,"hover_event":{"action":"show_text","value":{"text":"The maples are red as embers. The whole wood is burning, and nothing is consumed.","color":"#8F7430","bold":false,"italic":false}}}]
playsound minecraft:block.amethyst_block.resonate ambient @s ~ ~ ~ 1 0.7
playsound minecraft:block.note_block.chime ambient @s ~ ~ ~ 0.8 0.84
playsound minecraft:block.note_block.chime ambient @s ~ ~ ~ 0.6 1.12
playsound minecraft:block.note_block.bell ambient @s ~ ~ ~ 0.5 0.63
scoreboard players add @s rpg_x_pt 10
scoreboard players add @s rpg_ex_xp 10
function rpg:explore/milestone
function rpg:events/bt/explore
loot give @s loot rpg:world/currency
loot give @s loot rpg:forge/item/soul
tellraw @s ["",{"text":"〖见闻录〗","color":"#C9A646","bold":true,"italic":false},{"text":"  红枫林 记入见闻录　阅历 +10　探索点 +10","color":"#9C9A94","bold":false,"italic":false}]
execute if score @s rpg_xb_n matches 20.. run function rpg:quest/title/get_traveler
execute if score @s rpg_xb_n matches 5.. run function rpg:guide/done/biomes
