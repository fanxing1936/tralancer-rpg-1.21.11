scoreboard players set #wt rpg_tw 0
execute if score #sv rpg_tw matches 2 if score #busy rpg_tw matches 0 as @e[type=minecraft:marker,tag=rpg.tw.seed] at @s run function rpg:town/w/try
# 激活时还没加载的锚点：加载了再贴地、换标签
execute as @e[type=minecraft:marker,tag=rpg.tw.r,tag=!rpg.tw.seed,tag=!rpg.tw.r.h] at @s if entity @e[type=minecraft:marker,tag=rpg.tw.ctr,tag=!rpg.tw.pave,distance=..200] run function rpg:town/w/late
# 激活时还没加载的房子：加载了再排进地基队列
execute as @e[type=minecraft:marker,tag=rpg.tw.r.h,tag=!rpg.tw.fq] at @s if entity @e[type=minecraft:marker,tag=rpg.tw.ctr,distance=..200] run function rpg:town/w/late_h
execute as @e[type=minecraft:marker,tag=rpg.tw.wb] run function rpg:town/w/wb
# 营地、地标（单块结构）的 marker：加载了就处理
execute as @e[type=minecraft:marker,tag=rpg.st.h] run function rpg:town/w/st/h
execute as @e[type=minecraft:marker,tag=rpg.st.c] at @s run function rpg:town/w/st/c
execute as @e[type=minecraft:marker,tag=rpg.st.camp] at @s run function rpg:town/w/st/camp
execute as @e[type=minecraft:marker,tag=rpg.tw.ctr,tag=!rpg.tw.pave] if data entity @s data.late[0] at @s run function rpg:town/w/lp
