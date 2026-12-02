# 长弓 · 后跃射（as/at 玩家）
execute if score @s rpg_ac61 > #now rpg_art run return run function rpg:arts/cooling
scoreboard players operation @s rpg_ac61 = #now rpg_art
scoreboard players add @s rpg_ac61 100
scoreboard players set @s rpg_art_g1 0
item modify entity @s hotbar.0 rpg:arts/glint_off
scoreboard players set #k rpg_art 1
function rpg:arts/combo
scoreboard players operation @s rpg_art_lock = #now rpg_art
scoreboard players add @s rpg_art_lock 8
scoreboard players set @s rpg_art_last 1
function rpg:arts/pre
execute if score #air rpg_art matches 1 rotated ~ 35 run function rpg:arts/c/6/1/do
execute unless score #air rpg_art matches 1 run function rpg:arts/c/6/1/do
execute if score #hi rpg_art matches 1 run function rpg:arts/c/6/hi1
execute if score #hi rpg_art matches 2 run function rpg:arts/c/6/hi2
function rpg:arts/post
