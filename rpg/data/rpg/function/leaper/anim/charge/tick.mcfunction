# charge：25 刻，播完回到 idle。由 add_lufinal_models.py 生成。
execute if score @s rpg_llp_t matches 26.. run return run function rpg:leaper/anim/next
scoreboard players add @s rpg_llp_t 1
function rpg:leaper/anim/charge/at
