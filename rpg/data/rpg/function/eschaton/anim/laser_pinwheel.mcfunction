# 逻辑的「laser_pinwheel」-> 模型片段 laserpinwheel_in（as 载体）。由 add_lufinal_models.py 生成。
scoreboard players set @s rpg_lec_nx -1
execute if score @s rpg_lec_anim matches 17 run scoreboard players set @s rpg_lec_nx 12
execute if score @s rpg_lec_anim matches 17 run return run function rpg:eschaton/anim/enter/voidpool_exit
function rpg:eschaton/anim/enter/laserpinwheel_in
