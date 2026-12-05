# 一段非循环片段播完（as 载体）：接下一段。由 add_lufinal_models.py 生成。
execute if score @s rpg_lec_nx matches 0.. run return run function rpg:eschaton/anim/goto
execute if score @s rpg_lec_anim matches 3 run return run function rpg:eschaton/anim/enter/charge
execute if score @s rpg_lec_anim matches 22 run return run function rpg:eschaton/anim/enter/voidspew_loop
execute if score @s rpg_lec_anim matches 19 run return run function rpg:eschaton/anim/enter/voidpull_loop
execute if score @s rpg_lec_anim matches 12 run return run function rpg:eschaton/anim/enter/laserpinwheel_loop
execute if score @s rpg_lec_anim matches 8 run return run function rpg:eschaton/anim/enter/endermitescatter_loop
execute if score @s rpg_lec_anim matches 5 run return run function rpg:eschaton/anim/enter/endermitefeast_loop
function rpg:eschaton/anim/enter/idle
