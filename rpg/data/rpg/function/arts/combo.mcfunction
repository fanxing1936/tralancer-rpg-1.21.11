scoreboard players set #hi rpg_art 0
execute if score @s rpg_art_win >= #now rpg_art run scoreboard players add @s rpg_art_cnt 1
execute unless score @s rpg_art_win >= #now rpg_art run scoreboard players set @s rpg_art_cnt 1
scoreboard players operation @s rpg_art_win = #now rpg_art
scoreboard players add @s rpg_art_win 30
# 连击加成
scoreboard players operation #cb rpg_art = @s rpg_art_cnt
scoreboard players remove #cb rpg_art 1
scoreboard players set #m rpg_art 15
scoreboard players operation #cb rpg_art *= #m rpg_art
execute if score #cb rpg_art matches 90.. run scoreboard players set #cb rpg_art 90
# 顺序：相邻两招差 ±1 且方向不变就往下数，数满 5 = 高阶
scoreboard players operation #d rpg_art = #k rpg_art
scoreboard players operation #d rpg_art -= @s rpg_art_lk
function rpg:arts/seq
scoreboard players operation @s rpg_art_lk = #k rpg_art
execute if score @s rpg_art_sq matches 5.. run function rpg:arts/seq/done
# 连击用标题打在屏幕中间（用户 2026-12-02「连击直接用标题展现出来，增加打击感」）
execute if score #hi rpg_art matches 1.. run return run function rpg:arts/ctitle/hi
execute if score @s rpg_art_cnt matches 2.. run function rpg:arts/ctitle/n
