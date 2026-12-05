# 载体意外消失（如被一击打穿死亡保护）：按当前阶段推进切段或结算
execute if score #stage rpg_lub matches 20..40 run return 0
execute if score #stage rpg_lub matches 4 run return run function rpg:lucifer_boss/stage/end4_lost
execute if score #stage rpg_lub matches 3 run return run function rpg:lucifer_boss/stage/end3_lost
execute if score #stage rpg_lub matches 2 run return run function rpg:lucifer_boss/stage/end2_lost
function rpg:lucifer_boss/clear
