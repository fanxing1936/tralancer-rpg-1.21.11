# 七柱环不在就立起来（逻辑可能没走开场过场，比如调试直接开打）
execute unless entity @e[tag=rpg.luf.pilcol,limit=1] at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:lufinal/pillars/raise
