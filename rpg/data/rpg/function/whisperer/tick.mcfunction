# 低语者每刻：跟随与动画（as/at 载体）。
execute if entity @e[type=minecraft:vindicator,tag=rpg.lwh,limit=1] as @e[type=minecraft:vindicator,tag=rpg.lwh] at @s run function rpg:whisperer/follow
execute if entity @e[type=minecraft:item_display,tag=rpg.lwh.part,predicate=!rpg:whisperer/riding,limit=1] run kill @e[type=minecraft:item_display,tag=rpg.lwh.part,predicate=!rpg:whisperer/riding]
