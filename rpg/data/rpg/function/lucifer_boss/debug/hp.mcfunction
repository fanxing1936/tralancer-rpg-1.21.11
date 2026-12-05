# 宏参数：v（1..1000），立即改写当前 BOSS 血量并刷新血条。
$execute as @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run data merge entity @s {Health:$(v)f}
$scoreboard players set @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] rpg_lub_h $(v)
execute as @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run function rpg:lucifer_boss/bar
