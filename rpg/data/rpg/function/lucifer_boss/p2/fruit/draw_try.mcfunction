execute if score #f_pick rpg_lub matches 2..7 run return 0
scoreboard players add #tries rpg_lub 1
execute if score #tries rpg_lub matches 13.. run return 0
execute store result score #cand rpg_lub run random value 2..7
function rpg:lucifer_boss/p2/fruit/check_bit
execute if score #has_bit rpg_lub matches 1 run return run scoreboard players operation #f_pick rpg_lub = #cand rpg_lub
function rpg:lucifer_boss/p2/fruit/draw_try
