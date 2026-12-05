scoreboard players operation #nx rpg_lec = @s rpg_lec_nx
scoreboard players set @s rpg_lec_nx -1
execute if score #nx rpg_lec matches 0 run return run function rpg:eschaton/anim/enter/idle
execute if score #nx rpg_lec matches 1 run return run function rpg:eschaton/anim/enter/walk
execute if score #nx rpg_lec matches 2 run return run function rpg:eschaton/anim/enter/charge
execute if score #nx rpg_lec matches 3 run return run function rpg:eschaton/anim/enter/charge_in
execute if score #nx rpg_lec matches 4 run return run function rpg:eschaton/anim/enter/death
execute if score #nx rpg_lec matches 5 run return run function rpg:eschaton/anim/enter/endermitefeast_in
execute if score #nx rpg_lec matches 6 run return run function rpg:eschaton/anim/enter/endermitefeast_loop
execute if score #nx rpg_lec matches 7 run return run function rpg:eschaton/anim/enter/endermitefeast_out
execute if score #nx rpg_lec matches 8 run return run function rpg:eschaton/anim/enter/endermitescatter_in
execute if score #nx rpg_lec matches 9 run return run function rpg:eschaton/anim/enter/endermitescatter_loop
execute if score #nx rpg_lec matches 10 run return run function rpg:eschaton/anim/enter/endermitescatter_out
execute if score #nx rpg_lec matches 11 run return run function rpg:eschaton/anim/enter/intro
execute if score #nx rpg_lec matches 12 run return run function rpg:eschaton/anim/enter/laserpinwheel_in
execute if score #nx rpg_lec matches 13 run return run function rpg:eschaton/anim/enter/laserpinwheel_loop
execute if score #nx rpg_lec matches 14 run return run function rpg:eschaton/anim/enter/laserpinwheel_out
execute if score #nx rpg_lec matches 15 run return run function rpg:eschaton/anim/enter/turn_anticlockwise
execute if score #nx rpg_lec matches 16 run return run function rpg:eschaton/anim/enter/turn_clockwise
execute if score #nx rpg_lec matches 17 run return run function rpg:eschaton/anim/enter/voidpool_enter
execute if score #nx rpg_lec matches 18 run return run function rpg:eschaton/anim/enter/voidpool_exit
execute if score #nx rpg_lec matches 19 run return run function rpg:eschaton/anim/enter/voidpull_in
execute if score #nx rpg_lec matches 20 run return run function rpg:eschaton/anim/enter/voidpull_loop
execute if score #nx rpg_lec matches 21 run return run function rpg:eschaton/anim/enter/voidpull_out
execute if score #nx rpg_lec matches 22 run return run function rpg:eschaton/anim/enter/voidspew_in
execute if score #nx rpg_lec matches 23 run return run function rpg:eschaton/anim/enter/voidspew_loop
execute if score #nx rpg_lec matches 24 run return run function rpg:eschaton/anim/enter/voidspew_out
execute if score #nx rpg_lec matches 25 run return run function rpg:eschaton/anim/enter/walkreverse
