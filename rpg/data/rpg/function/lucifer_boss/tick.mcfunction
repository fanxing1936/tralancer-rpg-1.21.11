execute if score #nf_on rpg_lub matches 1 if score #cut rpg_lufinal matches 0 run function rpg:lucifer_boss/nofall/tick
execute unless score #fight rpg_lub matches 1 run return 0
# 过场中（#cut rpg_lufinal = 1..4）：战斗逻辑整体暂停，BOSS 无敌不出招，不判失败。
execute unless score #cut rpg_lufinal matches 0 run return run function rpg:lucifer_boss/cut/pause
execute as @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] at @s run function rpg:lucifer_boss/arena
