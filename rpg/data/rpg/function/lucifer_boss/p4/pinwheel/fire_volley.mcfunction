scoreboard players set #vn rpg_lub 8
execute if score @s rpg_lub_h matches ..750 run scoreboard players set #vn rpg_lub 10
execute if score @s rpg_lub_h matches ..500 run scoreboard players set #vn rpg_lub 12
execute if score @s rpg_lub_h matches ..250 run scoreboard players set #vn rpg_lub 16
execute store result storage rpg:lub_m m.n int 1 run scoreboard players get #vn rpg_lub
function rpg:lufinal/fx/pinwheel/volley with storage rpg:lub_m m
execute if score #vn rpg_lub matches 8 run return run function rpg:lucifer_boss/p4/pinwheel/ring_8
execute if score #vn rpg_lub matches 10 run return run function rpg:lucifer_boss/p4/pinwheel/ring_10
execute if score #vn rpg_lub matches 12 run return run function rpg:lucifer_boss/p4/pinwheel/ring_12
function rpg:lucifer_boss/p4/pinwheel/ring_16
