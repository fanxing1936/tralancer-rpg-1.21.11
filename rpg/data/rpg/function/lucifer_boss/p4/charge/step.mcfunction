# 保持在坑底半径 54 格以内冲锋
execute positioned ^ ^ ^1.4 if entity @e[type=minecraft:marker,tag=rpg.lub.center,distance=..54] run tp @s ~ ~ ~
function rpg:lufinal/fx/charge/dash
execute as @e[tag=rpg.unit.f,distance=..2.8] run function rpg:lucifer_boss/p4/charge/dmg
