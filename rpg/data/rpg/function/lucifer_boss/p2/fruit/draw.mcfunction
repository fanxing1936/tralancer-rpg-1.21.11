execute unless score #fbag rpg_lub matches 1.. run scoreboard players set #fbag rpg_lub 252
scoreboard players set #f_pick rpg_lub 0
scoreboard players set #tries rpg_lub 0
function rpg:lucifer_boss/p2/fruit/draw_try
execute if score #f_pick rpg_lub matches 0 run function rpg:lucifer_boss/p2/fruit/draw_scan
function rpg:lucifer_boss/p2/fruit/draw_commit
