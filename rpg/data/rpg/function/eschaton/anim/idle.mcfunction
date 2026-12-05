# 逻辑的「idle」-> 模型片段 idle（as 载体）。由 add_lufinal_models.py 生成。
scoreboard players set @s rpg_lec_nx -1
execute if score @s rpg_lec_anim matches 22 run return run function rpg:eschaton/anim/enter/voidspew_out
execute if score @s rpg_lec_anim matches 23 run return run function rpg:eschaton/anim/enter/voidspew_out
execute if score @s rpg_lec_anim matches 19 run return run function rpg:eschaton/anim/enter/voidpull_out
execute if score @s rpg_lec_anim matches 20 run return run function rpg:eschaton/anim/enter/voidpull_out
execute if score @s rpg_lec_anim matches 12 run return run function rpg:eschaton/anim/enter/laserpinwheel_out
execute if score @s rpg_lec_anim matches 13 run return run function rpg:eschaton/anim/enter/laserpinwheel_out
execute if score @s rpg_lec_anim matches 8 run return run function rpg:eschaton/anim/enter/endermitescatter_out
execute if score @s rpg_lec_anim matches 9 run return run function rpg:eschaton/anim/enter/endermitescatter_out
execute if score @s rpg_lec_anim matches 5 run return run function rpg:eschaton/anim/enter/endermitefeast_out
execute if score @s rpg_lec_anim matches 6 run return run function rpg:eschaton/anim/enter/endermitefeast_out
execute if score @s rpg_lec_anim matches 17 run return run function rpg:eschaton/anim/enter/voidpool_exit
function rpg:eschaton/anim/enter/idle
