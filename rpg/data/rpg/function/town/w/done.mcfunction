# 镇建好（as 镇中心 marker）：已加载的锚点贴地、换正式标签；清掉落物；#s 3、#rpg:town_built
tag @s remove rpg.tw.pave
scoreboard players set #busy rpg_tw 0
execute positioned ~-128 -64 ~-128 run kill @e[type=minecraft:item,dx=256,dy=1100,dz=256]
execute positioned ~-128 -64 ~-128 run execute as @e[type=minecraft:marker,tag=rpg.tw.r,tag=!rpg.tw.r.h,dx=256,dy=1100,dz=256] at @s run function rpg:town/w/late
# 复活点锚（c）可能还没加载：等它加载了再算建好（second → wb）
tag @s add rpg.tw.wb
function rpg:town/w/wb
