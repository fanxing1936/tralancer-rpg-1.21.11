execute if score #pull_n rpg_lub matches 2.. run return run function rpg:lucifer_boss/p4/pinwheel/start
scoreboard players add #pull_n rpg_lub 1
scoreboard players set @s rpg_lub_st 1
scoreboard players set @s rpg_lub_sk 46
scoreboard players set @s rpg_lub_t 0
scoreboard players set #m4_active rpg_lub 0
data merge entity @s {NoAI:1b}
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:eschaton/anim/void_pull
function rpg:lufinal/fx/pull/start
# 第二次虚空拉扯：召唤米迦勒虚影 4（羽翼钉地：拉扯减半 + 外圈爆炸提前 1s 预警）
execute if score #pull_n rpg_lub matches 2 if score #m4_done rpg_lub matches 0 run function rpg:lucifer_boss/p4/pull/call_m4
