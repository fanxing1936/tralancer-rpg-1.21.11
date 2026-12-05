# 玩家打中路西法终战载体（as 玩家）：合成多人减伤 × 破绽易伤 × 玩家增益，下一刻按 damage_dealt 增量结算。
advancement revoke @s only rpg:lucifer_boss/hit_boss
scoreboard players set #mult rpg_lub 100
# 1) 多人减伤：每多 1 名玩家 -10%，最多 -40%（2人90 / 3人80 / 4人70 / 5+人60）
execute if score #pc rpg_lub matches 2 run scoreboard players set #mult rpg_lub 90
execute if score #pc rpg_lub matches 3 run scoreboard players set #mult rpg_lub 80
execute if score #pc rpg_lub matches 4 run scoreboard players set #mult rpg_lub 70
execute if score #pc rpg_lub matches 5.. run scoreboard players set #mult rpg_lub 60
# 2) BOSS 破绽窗口
execute if entity @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.throne,limit=1] run function rpg:lucifer_boss/hit/mul_150
execute if entity @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.m2_open,limit=1] run function rpg:lucifer_boss/hit/mul_150
execute if entity @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lub.digest,limit=1] run function rpg:lucifer_boss/hit/mul_200
# 3) 玩家增益：金苹果 +40%，逆圣化 +30%
execute if score @s rpg_lub_ap matches 1.. run function rpg:lucifer_boss/hit/mul_140
execute if entity @s[tag=rpg.lub.sanct] run function rpg:lucifer_boss/hit/mul_130
scoreboard players operation @s rpg_lub_v = #mult rpg_lub
execute unless score @s rpg_lub_v matches 100 run tag @s add rpg.lub.pend
