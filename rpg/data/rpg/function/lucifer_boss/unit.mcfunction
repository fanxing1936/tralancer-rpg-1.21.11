execute if entity @s[tag=rpg.lub.paused] run function rpg:lucifer_boss/cut/resume_one
execute if entity @s[tag=!rpg.lub.hp] run return run function rpg:lucifer_boss/hp_init
execute if score #tick rpg_lub matches 0 run function rpg:lucifer_boss/read_hp
scoreboard players operation #m rpg_lub = #tick rpg_lub
scoreboard players set #k rpg_lub 4
scoreboard players operation #m rpg_lub %= #k rpg_lub
execute if score #m rpg_lub matches 0 run function rpg:lucifer_boss/read_hp
execute if score @s rpg_lub matches 1 if score @s rpg_lub_h matches ..1 run return run function rpg:lucifer_boss/stage/end1
execute if score @s rpg_lub matches 2 if score @s rpg_lub_h matches ..1 run return run function rpg:lucifer_boss/stage/end2
execute if score @s rpg_lub matches 3 if score @s rpg_lub_h matches ..1 run return run function rpg:lucifer_boss/stage/end3
execute if score @s rpg_lub matches 4 if score @s rpg_lub_h matches ..1 run return run function rpg:lucifer_boss/stage/end4
execute if score @s rpg_lub matches 3 run return run function rpg:lucifer_boss/p3/tick
execute if score @s rpg_lub matches 4 run return run function rpg:lucifer_boss/p4/tick
execute if score @s rpg_lub matches 1 if score @s rpg_lub_h matches ..500 unless entity @s[tag=rpg.lub.throne_done] unless score @s rpg_l2_sk matches 16 run return run function rpg:lucifer_boss/p1/throne/start
execute if score @s rpg_lub matches 2 if score @s rpg_lub_stag matches 1.. run return run function rpg:lucifer_boss/p2/stag_tick
execute if score @s rpg_lub matches 2 if score @s rpg_lub_m2 matches 1.. run return run function rpg:lucifer_boss/p2/m2_tick
function rpg:lucifer_fight/tick
scoreboard players add @s rpg_lub_c 1
function rpg:lucifer_boss/schedule
