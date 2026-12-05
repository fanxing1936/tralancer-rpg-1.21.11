# 撒旦每刻：跟随与动画（as/at 载体）。
execute if entity @e[type=minecraft:vindicator,tag=rpg.lsh,limit=1] as @e[type=minecraft:vindicator,tag=rpg.lsh] at @s run function rpg:satan_heart/follow
execute if entity @e[type=minecraft:item_display,tag=rpg.lsh.part,predicate=!rpg:satan_heart/riding,limit=1] run kill @e[type=minecraft:item_display,tag=rpg.lsh.part,predicate=!rpg:satan_heart/riding]
