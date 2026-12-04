execute if score #hunt_won rpg_bg matches 1 run return run function rpg:events/end
execute as @a if score @s rpg_bg_id = #h_hunt rpg_bg run function rpg:bossgen/hunt/on_kill_hunter
function rpg:events/end
