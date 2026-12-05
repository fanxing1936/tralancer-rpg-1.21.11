# 三阶段七罪合奏（宏 a,b）：两柱光链 + BOSS 头顶的合奏印
function rpg:lufinal/pillars/ensure
$execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:lufinal/pillars/on/$(a)
$execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:lufinal/pillars/on/$(b)
$execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:lufinal/pillars/chain/$(a)
$execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:lufinal/pillars/chain/$(b)
$function rpg:lufinal/pillars/duet_sigil/$(a)_$(b)
