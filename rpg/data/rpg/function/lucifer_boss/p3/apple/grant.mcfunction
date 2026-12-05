function rpg:lufinal/apple/pickup
# 15 秒伤害 +40%，魔化 +10（签了七罪契约再 +10）
scoreboard players set @s rpg_lub_ap 300
scoreboard players add @s rpg_taint 10
execute if score @s rpg_pact matches 1..7 run scoreboard players add @s rpg_taint 10
execute if score @s rpg_taint matches 101.. run scoreboard players set @s rpg_taint 100
