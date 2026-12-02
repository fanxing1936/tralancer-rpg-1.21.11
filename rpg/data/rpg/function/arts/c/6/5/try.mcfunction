# 长弓 · 穿云箭（as/at 玩家）
execute unless score @s rpg_au6 matches 4.. run return run function rpg:arts/say {m:"「穿云箭」还没解锁：原质页 →「武技」花 1 点技能点"}
execute if score @s rpg_ac65 > #now rpg_art run return run function rpg:arts/cooling
scoreboard players operation @s rpg_ac65 = #now rpg_art
scoreboard players add @s rpg_ac65 100
scoreboard players set @s rpg_art_g5 0
item modify entity @s hotbar.4 rpg:arts/glint_off
scoreboard players set #k rpg_art 5
function rpg:arts/combo
scoreboard players operation @s rpg_art_lock = #now rpg_art
scoreboard players add @s rpg_art_lock 8
scoreboard players set @s rpg_art_last 5
function rpg:arts/pre
execute if score @s rpg_art_cls matches 1..5 run function rpg:arts/lunge
execute if score #air rpg_art matches 1 rotated ~ 35 run function rpg:arts/c/6/5/do
execute unless score #air rpg_art matches 1 run function rpg:arts/c/6/5/do
execute if score #hi rpg_art matches 1 run function rpg:arts/c/6/hi1
execute if score #hi rpg_art matches 2 run function rpg:arts/c/6/hi2
function rpg:arts/post
