# 长剑 · 回身斩（as/at 玩家）
execute unless score @s rpg_au1 matches 3.. run return run function rpg:arts/say {m:"「回身斩」还没解锁：原质页 →「武技」花 1 点技能点"}
execute if score @s rpg_ac14 > #now rpg_art run return run function rpg:arts/cooling
scoreboard players operation @s rpg_ac14 = #now rpg_art
scoreboard players add @s rpg_ac14 100
scoreboard players set @s rpg_art_g4 0
item modify entity @s hotbar.3 rpg:arts/glint_off
scoreboard players set #k rpg_art 4
function rpg:arts/combo
scoreboard players operation @s rpg_art_lock = #now rpg_art
scoreboard players add @s rpg_art_lock 8
scoreboard players set @s rpg_art_last 4
function rpg:arts/pre
execute if score @s rpg_art_cls matches 1..5 run function rpg:arts/lunge
execute if score #air rpg_art matches 1 rotated ~ 35 run function rpg:arts/c/1/4/do
execute unless score #air rpg_art matches 1 run function rpg:arts/c/1/4/do
function rpg:arts/rune
execute if score #hi rpg_art matches 1 run function rpg:arts/c/1/hi1
execute if score #hi rpg_art matches 2 run function rpg:arts/c/1/hi2
function rpg:arts/post
