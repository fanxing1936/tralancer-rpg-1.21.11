# 原质：记打过、给阅历（add_sephira.py）
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:sephira/boss/lucifer
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run scoreboard players set @e[tag=rpg.unit,distance=..96] rpg_taint 0
# 装备养成：傲慢之源与符石
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run loot spawn ~ ~1 ~ loot rpg:forge/boss/pride
# 首领调度：胜利钩子（add_bossgen.py）
function rpg:bossgen/b/lucifer/on_victory
function rpg:lucifer_boss/clear
