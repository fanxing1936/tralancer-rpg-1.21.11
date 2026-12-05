scoreboard players add @s rpg_lub_b 1
execute if score @s rpg_lub_b matches 4.. run scoreboard players set @s rpg_lub_b 0
execute if score @s rpg_lub_b matches 0 run return run function rpg:lucifer_boss/p2/qvine/start
execute if score @s rpg_lub_b matches 1 run return run function rpg:lucifer_boss/p2/whisperer/start
execute if score @s rpg_lub_b matches 2 run return run function rpg:lucifer_boss/p2/leaper/start
function rpg:lucifer_boss/p2/seed/start
