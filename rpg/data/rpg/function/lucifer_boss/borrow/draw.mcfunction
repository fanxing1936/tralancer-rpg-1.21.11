# 从未用过的六柱（2..7）里随机抽一柱，结果写进 #pick_lord rpg_lub；绝不连用同一柱。
execute unless score #bag rpg_lub matches 1.. run scoreboard players set #bag rpg_lub 252
scoreboard players set #pick_lord rpg_lub 0
scoreboard players set #tries rpg_lub 0
function rpg:lucifer_boss/borrow/draw_try
# 保底线性扫描：若随机 12 次未命中（如只剩 1 柱且撞上 #last_lord），顺序取可用柱
execute if score #pick_lord rpg_lub matches 0 run function rpg:lucifer_boss/borrow/draw_scan
function rpg:lucifer_boss/borrow/draw_commit
