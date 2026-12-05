# 米迦勒 2：斩断藤蔓 + 劈开树干，花心露出 6 秒（受到伤害 x1.5）
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] as @e[type=minecraft:player,distance=..96] run function rpg:lucifer_boss/michael/free_player
execute as @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run function rpg:lucifer_boss/michael/open_tree
