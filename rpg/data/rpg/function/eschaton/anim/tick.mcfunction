# 艾斯卡顿动画（as 载体）。rpg_lec_anim = 当前片段，rpg_lec_t = 已播放刻数。
execute unless score @s rpg_lec_anim matches 0.. run function rpg:eschaton/anim/init
# 每 4 刻量一次水平位移：走过 8/100 格以上记为在走，没走就回 idle
scoreboard players add @s rpg_lec_mc 1
execute if score @s rpg_lec_mc matches 4.. run function rpg:eschaton/anim/stride
execute if score @s rpg_lec_anim matches 0 if score @s rpg_lec_mv matches 1.. run return run function rpg:eschaton/anim/enter/walk
execute if score @s rpg_lec_anim matches 1 if score @s rpg_lec_mv matches 0 run return run function rpg:eschaton/anim/enter/idle
execute if score @s rpg_lec_anim matches 0 run return run function rpg:eschaton/anim/idle/tick
execute if score @s rpg_lec_anim matches 1 run return run function rpg:eschaton/anim/walk/tick
execute if score @s rpg_lec_anim matches 2 run return run function rpg:eschaton/anim/charge/tick
execute if score @s rpg_lec_anim matches 3 run return run function rpg:eschaton/anim/charge_in/tick
execute if score @s rpg_lec_anim matches 4 run return run function rpg:eschaton/anim/death/tick
execute if score @s rpg_lec_anim matches 5 run return run function rpg:eschaton/anim/endermitefeast_in/tick
execute if score @s rpg_lec_anim matches 6 run return run function rpg:eschaton/anim/endermitefeast_loop/tick
execute if score @s rpg_lec_anim matches 7 run return run function rpg:eschaton/anim/endermitefeast_out/tick
execute if score @s rpg_lec_anim matches 8 run return run function rpg:eschaton/anim/endermitescatter_in/tick
execute if score @s rpg_lec_anim matches 9 run return run function rpg:eschaton/anim/endermitescatter_loop/tick
execute if score @s rpg_lec_anim matches 10 run return run function rpg:eschaton/anim/endermitescatter_out/tick
execute if score @s rpg_lec_anim matches 11 run return run function rpg:eschaton/anim/intro/tick
execute if score @s rpg_lec_anim matches 12 run return run function rpg:eschaton/anim/laserpinwheel_in/tick
execute if score @s rpg_lec_anim matches 13 run return run function rpg:eschaton/anim/laserpinwheel_loop/tick
execute if score @s rpg_lec_anim matches 14 run return run function rpg:eschaton/anim/laserpinwheel_out/tick
execute if score @s rpg_lec_anim matches 15 run return run function rpg:eschaton/anim/turn_anticlockwise/tick
execute if score @s rpg_lec_anim matches 16 run return run function rpg:eschaton/anim/turn_clockwise/tick
execute if score @s rpg_lec_anim matches 17 run return run function rpg:eschaton/anim/voidpool_enter/tick
execute if score @s rpg_lec_anim matches 18 run return run function rpg:eschaton/anim/voidpool_exit/tick
execute if score @s rpg_lec_anim matches 19 run return run function rpg:eschaton/anim/voidpull_in/tick
execute if score @s rpg_lec_anim matches 20 run return run function rpg:eschaton/anim/voidpull_loop/tick
execute if score @s rpg_lec_anim matches 21 run return run function rpg:eschaton/anim/voidpull_out/tick
execute if score @s rpg_lec_anim matches 22 run return run function rpg:eschaton/anim/voidspew_in/tick
execute if score @s rpg_lec_anim matches 23 run return run function rpg:eschaton/anim/voidspew_loop/tick
execute if score @s rpg_lec_anim matches 24 run return run function rpg:eschaton/anim/voidspew_out/tick
execute if score @s rpg_lec_anim matches 25 run return run function rpg:eschaton/anim/walkreverse/tick
