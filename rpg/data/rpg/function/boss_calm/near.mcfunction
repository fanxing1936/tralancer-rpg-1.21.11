# 64 格内是不是正在打 BOSS（at 它）：返回 1 / 0
execute if entity @e[type=minecraft:marker,tag=rpg.slb.center,distance=..64] run return 1
execute if entity @e[type=minecraft:marker,tag=rpg.jqb.center,distance=..64] run return 1
execute if entity @e[type=minecraft:marker,tag=rpg.mkb.center,distance=..64] run return 1
execute if entity @e[type=minecraft:marker,tag=rpg.lub.center,distance=..64] run return 1
execute if entity @e[type=minecraft:marker,tag=rpg.usb.center,distance=..64] run return 1
execute if entity @e[type=minecraft:marker,tag=rpg.pf.center,distance=..64] run return 1
execute if entity @e[type=minecraft:vindicator,tag=rpg.advent,distance=..64] run return 1
return 0
