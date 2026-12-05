# 二阶段失乐园：首次播 L08；第二次（血量 333）放完时唤出米迦勒虚影 2
scoreboard players add #p2_ult_n rpg_lub 1
function rpg:lucifer_boss/vo/l08
execute if score #m2_done rpg_lub matches 0 if score #p2_ult_n rpg_lub matches 2 run function rpg:lucifer_boss/michael/mark2
execute if score #m2_done rpg_lub matches 0 if score #ult rpg_lub matches 2 run function rpg:lucifer_boss/michael/mark2
function rpg:lucifer_fight/ult/warn
