execute if score #ult rpg_lub matches 1 run tag @s add rpg.lub.u1
execute if score #ult rpg_lub matches 2 run tag @s add rpg.lub.u2
scoreboard players set @s rpg_lub_c 0
scoreboard players set @s rpg_dm_cd 70
execute if entity @s[tag=rpg.lu.phase2] run return run function rpg:lucifer_boss/ult_p2
# 一阶段万蛇加冕：首次播 L04；第二次（血量 375）唤出米迦勒虚影 1（本次大招伤害 -50%）
scoreboard players add #p1_ult_n rpg_lub 1
function rpg:lucifer_boss/vo/l04
execute if score #m1_done rpg_lub matches 0 if score #p1_ult_n rpg_lub matches 2 run function rpg:lucifer_boss/michael/call1
execute if score #m1_done rpg_lub matches 0 if score #ult rpg_lub matches 2 run function rpg:lucifer_boss/michael/call1
function rpg:lucifer_fight/p1/ult/warn
