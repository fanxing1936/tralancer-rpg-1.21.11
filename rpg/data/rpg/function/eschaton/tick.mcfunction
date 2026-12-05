# 艾斯卡顿每刻：跟随与动画（as/at 载体）。
execute if entity @e[type=minecraft:vindicator,tag=rpg.lec,limit=1] as @e[type=minecraft:vindicator,tag=rpg.lec] at @s run function rpg:eschaton/follow
execute if entity @e[type=minecraft:item_display,tag=rpg.lec.part,predicate=!rpg:eschaton/riding,limit=1] run kill @e[type=minecraft:item_display,tag=rpg.lec.part,predicate=!rpg:eschaton/riding]
