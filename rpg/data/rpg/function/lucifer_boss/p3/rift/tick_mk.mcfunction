# 每道裂隙的守护标记（as/at rpg.lub.rift_mk）：若对应碰撞体被打碎或寿命到期，立刻关闭裂隙
scoreboard players remove @s rpg_lub_t 1
scoreboard players operation #cid rpg_lub = @s rpg_lub_id
scoreboard players set #found rpg_lub 0
execute as @e[tag=rpg.lub.rift] if score @s rpg_lub_id = #cid rpg_lub run scoreboard players set #found rpg_lub 1
execute if score #found rpg_lub matches 0 run return run function rpg:lucifer_boss/p3/rift/close_mk
execute if score @s rpg_lub_t matches ..0 run return run function rpg:lucifer_boss/p3/rift/expire_mk
