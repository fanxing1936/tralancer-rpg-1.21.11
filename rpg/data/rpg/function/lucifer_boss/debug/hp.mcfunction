# 宏参数：v（1..1000），立即改写当前 BOSS 血量并刷新血条。
# 虚拟血池（0.1 血）：真血保持满格
$scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] rpg_lub_v $(v)0
execute as @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run data merge entity @s {Health:1000f}
$scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] rpg_lub_h $(v)
execute as @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run function rpg:lucifer_boss/bar
