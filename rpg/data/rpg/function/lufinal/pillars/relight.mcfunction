# 四阶段七罪归一（宏 lord）：已化成水晶的第 lord 柱复燃（柱身水晶换成领主色）
function rpg:lufinal/pillars/ensure
$execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:lufinal/pillars/on/$(lord)
$function rpg:lufinal/pillars/tint/$(lord)
