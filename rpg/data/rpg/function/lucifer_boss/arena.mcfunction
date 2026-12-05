scoreboard players add #tick rpg_lub 1
# 等待过场 B/C/D 回调期间（#stage = 20/30/40）不做实体检查或判负
execute if score #stage rpg_lub matches 20..40 run return 0
# 统计坑底平地（半径 60 格）内的真玩家人数（严格排除友军与旁观/创造）
execute as @e[type=minecraft:player,gamemode=!spectator,gamemode=!creative,distance=..62] run function rpg:lucifer_boss/part/mark
execute store result score #pc rpg_lub if entity @e[type=minecraft:player,gamemode=!spectator,gamemode=!creative,distance=..62]
execute if score #pc rpg_lub matches 1.. run scoreboard players set #empty rpg_lub 0
execute if score #pc rpg_lub matches 1.. run scoreboard players set #wipe_t rpg_lub 0
execute if score #pc rpg_lub matches 0 run function rpg:lucifer_boss/arena_empty
execute unless score #fight rpg_lub matches 1 run return 0
# 玩家状态推进（金苹果、虚空触印、低语者定身、伤害倍率结算）
execute as @e[type=minecraft:player,distance=..96] run function rpg:lucifer_boss/player_tick
# 检查载体是否存在
execute unless entity @e[type=minecraft:vindicator,tag=rpg.lub,distance=..186] run return run function rpg:lucifer_boss/lost_unit
bossbar set rpg:lucifer_boss players @a[distance=..96]
execute as @e[type=minecraft:vindicator,tag=rpg.lub,distance=..186] at @s run function rpg:lucifer_boss/unit
# 分阶段子实体推进（防在 stage/end 切段后仍跑旧段子实体）
execute if score #stage rpg_lub matches 2 run function rpg:lucifer_boss/p2/tick_sub
execute if score #stage rpg_lub matches 3 run function rpg:lucifer_boss/p3/tick_sub
execute if score #stage rpg_lub matches 4 run function rpg:lucifer_boss/p4/tick_sub
execute if score #stage rpg_lub matches 1..2 run function rpg:lucifer_boss/music/tick
