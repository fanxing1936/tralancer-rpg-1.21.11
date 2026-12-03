execute if entity @s[tag=rpg.gd.goal_on] run return run function rpg:guide/goal_off
execute if entity @s[tag=rpg.gd.goal_off] run return run function rpg:guide/goal_on
execute if score @s rpg_sef matches ..2 run return run function rpg:guide/goal_off
function rpg:guide/goal_on
