# voidpool_enter：32 刻，播完回到 idle。由 add_lufinal_models.py 生成。
execute if score @s rpg_lec_t matches 33.. run return 0
scoreboard players add @s rpg_lec_t 1
function rpg:eschaton/anim/voidpool_enter/at
