scoreboard players set @s rpg_dm_cd 70
scoreboard players set #ult rpg_lub 0
execute if score @s rpg_lub matches 1 if score @s rpg_lub_h matches ..626 unless entity @s[tag=rpg.lub.u1] run scoreboard players set #ult rpg_lub 1
execute if score @s rpg_lub matches 1 if score @s rpg_lub_h matches ..376 unless entity @s[tag=rpg.lub.u2] run scoreboard players set #ult rpg_lub 2
execute if score @s rpg_lub matches 1 if score #ult rpg_lub matches 0 if score @s rpg_lub_c matches 900.. run scoreboard players set #ult rpg_lub 9
execute if score @s rpg_lub matches 2 if score @s rpg_lub_h matches ..668 unless entity @s[tag=rpg.lub.u1] run scoreboard players set #ult rpg_lub 1
execute if score @s rpg_lub matches 2 if score @s rpg_lub_h matches ..334 unless entity @s[tag=rpg.lub.u2] run scoreboard players set #ult rpg_lub 2
execute if score @s rpg_lub matches 2 if score #ult rpg_lub matches 0 if score @s rpg_lub_c matches 1200.. run scoreboard players set #ult rpg_lub 9
execute if score #ult rpg_lub matches 1.. run return run function rpg:lucifer_boss/ult
# 一阶段：每第 4 次出招改为七罪借权
execute if score @s rpg_lub matches 1 run scoreboard players add @s rpg_lub_b 1
execute if score @s rpg_lub matches 1 if score @s rpg_lub_b matches 4.. run return run function rpg:lucifer_boss/p1/borrow/start
# 一、二阶段：每 3 次出招一次最终 Boss 独有/新招
scoreboard players add @s rpg_lub_k 1
execute if score @s rpg_lub matches 2 if score @s rpg_lub_k matches 2 run return run function rpg:lucifer_boss/p2/new/pick
execute if score @s rpg_lub_k matches 3.. run return run function rpg:lucifer_boss/fs/pick
tag @s add rpg.dm.cast
execute if entity @s[tag=rpg.lu.phase2] run function rpg:lucifer_fight/cast
execute unless entity @s[tag=rpg.lu.phase2] run function rpg:lucifer_fight/p1/cast
tag @s remove rpg.dm.cast
