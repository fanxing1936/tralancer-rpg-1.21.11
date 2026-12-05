# 检查攻击者 2 秒（40 刻）触发冷却
scoreboard players operation #cd rpg_lub = #now rpg_lub
scoreboard players operation #cd rpg_lub -= @e[tag=rpg.unit,tag=rpg.lub.be_att,limit=1] rpg_lub_t
execute if score @e[tag=rpg.unit,tag=rpg.lub.be_att,limit=1] rpg_lub_t matches 1.. if score #cd rpg_lub matches ..39 run return 0
scoreboard players operation @e[tag=rpg.unit,tag=rpg.lub.be_att,limit=1] rpg_lub_t = #now rpg_lub
scoreboard players set @s rpg_lub_vm 0
tag @s remove rpg.lub.be_mark
damage @s 6 rpg:begin_end_void by @e[tag=rpg.unit,tag=rpg.lub.be_att,limit=1]
# 对首领触发虚空爆发时回复攻击者 2 点生命（1 颗心）
execute if entity @s[tag=rpg.lub] as @e[tag=rpg.unit,tag=rpg.lub.be_att,limit=1] run function rpg:lucifer_boss/weapon/heal_2
execute if entity @s[tag=rpg.demon] unless entity @s[tag=rpg.lub] as @e[tag=rpg.unit,tag=rpg.lub.be_att,limit=1] run function rpg:lucifer_boss/weapon/heal_2
