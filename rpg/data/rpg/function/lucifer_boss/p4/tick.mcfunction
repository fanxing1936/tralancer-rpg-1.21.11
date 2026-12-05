tp @e[tag=rpg.lub.rig,limit=1] ~ ~ ~ ~ 0
scoreboard players add @s rpg_lub_c 1
# 血量 <= 150：立刻触发狂暴 + 逆圣化（全场一次）
execute if score #enraged rpg_lub matches 0 if score @s rpg_lub_h matches ..150 run function rpg:lucifer_boss/p4/enrage
# 狂暴期激光风车每 20s 必出计时
execute if score #enraged rpg_lub matches 1 if score #pinwheel_cd rpg_lub matches 1.. run scoreboard players remove #pinwheel_cd rpg_lub 1
execute if score @s rpg_lub_st matches 1 run return run function rpg:lucifer_boss/p4/skill_tick
# 血量 <= 300：七罪归一（全场一次，优先级最高）
execute if score #sins_one_done rpg_lub matches 0 if score @s rpg_lub_h matches ..300 run return run function rpg:lucifer_boss/p4/sins_one/start
# 狂暴 20s 到点必出激光风车
execute if score #enraged rpg_lub matches 1 if score #pinwheel_cd rpg_lub matches ..0 run return run function rpg:lucifer_boss/p4/pinwheel/force
execute if score @s rpg_lub_cd matches 1.. run return run scoreboard players remove @s rpg_lub_cd 1
execute if entity @e[tag=rpg.unit.f,distance=..58] run function rpg:lucifer_boss/p4/pick
