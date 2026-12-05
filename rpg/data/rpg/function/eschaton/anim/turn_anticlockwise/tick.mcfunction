# turn_anticlockwise：23 刻，播完回到 idle。由 add_lufinal_models.py 生成。
execute if score @s rpg_lec_t matches 24.. run return run function rpg:eschaton/anim/next
scoreboard players add @s rpg_lec_t 1
function rpg:eschaton/anim/turn_anticlockwise/at
