# 跃叶每刻：跟随与动画（as/at 载体）。
execute if entity @e[type=minecraft:vindicator,tag=rpg.llp,limit=1] as @e[type=minecraft:vindicator,tag=rpg.llp] at @s run function rpg:leaper/follow
execute if entity @e[type=minecraft:item_display,tag=rpg.llp.part,predicate=!rpg:leaper/riding,limit=1] run kill @e[type=minecraft:item_display,tag=rpg.llp.part,predicate=!rpg:leaper/riding]
