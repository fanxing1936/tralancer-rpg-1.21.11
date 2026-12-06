# 召唤后直接打到一阶段底线，走正常的变身演出进入二阶段。
function rpg:lucifer_boss/debug/clear
function rpg:lucifer_boss/summon
tag @e[type=minecraft:vindicator,tag=rpg.lub,limit=1,sort=nearest] add rpg.lub.hp
execute as @e[type=minecraft:vindicator,tag=rpg.lub,limit=1,sort=nearest] run function rpg:lucifer_boss/refill
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,limit=1,sort=nearest] rpg_lub_v 10
execute as @e[type=minecraft:vindicator,tag=rpg.lub,limit=1,sort=nearest] run function rpg:lucifer_boss/read_hp
scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,limit=1,sort=nearest] rpg_lub_h 1
