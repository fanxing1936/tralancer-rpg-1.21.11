# 借权前 0.8 秒（宏 lord）：点亮第 lord 柱、罪印、光链连到路西法
function rpg:lufinal/pillars/ensure
$execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:lufinal/pillars/on/$(lord)
$execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:lufinal/pillars/chain/$(lord)
