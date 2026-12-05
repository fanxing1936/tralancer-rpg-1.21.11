# 树硬直 2 秒（不打断正在释放的失乐园）
execute unless score @s rpg_l2_sk matches 6 run function rpg:lucifer_fight/cancel
scoreboard players set @s rpg_lub_stag 40
function rpg:lucifer_fight/hold
