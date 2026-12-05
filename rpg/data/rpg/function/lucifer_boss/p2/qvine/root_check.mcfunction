# 若对应碰撞体已被玩家打死，立即播缩回动作
execute if entity @s[tag=rpg.luv.dying] run return 0
scoreboard players operation #qid rpg_lub = @s rpg_lub_id
scoreboard players set #found rpg_lub 0
execute as @e[tag=rpg.lub.qvine] if score @s rpg_lub_id = #qid rpg_lub run scoreboard players set #found rpg_lub 1
execute if score #found rpg_lub matches 0 run function rpg:lucifer_vine/retract
