# 罪果跟着树（每刻，at 树）
tp @e[type=minecraft:text_display,tag=rpg.luf.fr2] ~1.6 ~9 ~2.77
tp @e[type=minecraft:text_display,tag=rpg.luf.fr3] ~3.2 ~9.8 ~0
tp @e[type=minecraft:text_display,tag=rpg.luf.fr4] ~1.6 ~9 ~-2.77
tp @e[type=minecraft:text_display,tag=rpg.luf.fr5] ~-1.6 ~9.8 ~-2.77
tp @e[type=minecraft:text_display,tag=rpg.luf.fr6] ~-3.2 ~9 ~-0
tp @e[type=minecraft:text_display,tag=rpg.luf.fr7] ~-1.6 ~9.8 ~2.77
tp @e[type=minecraft:text_display,tag=rpg.luf.gapple] ~ ~10.6 ~
execute if predicate rpg:lufinal/chance_40 at @e[type=minecraft:text_display,tag=rpg.luf.gapple,limit=1] run particle minecraft:dust{color:[0.66,0.55,1.00],scale:1.2} ~ ~ ~ 0.5 0.5 0.5 0 6 force @a[distance=..96]
