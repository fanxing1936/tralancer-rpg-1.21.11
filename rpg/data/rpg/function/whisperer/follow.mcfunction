# 部件骑在载体上：位置随载体，朝向每刻对齐载体身体朝向；姿势交给动画。
execute on passengers run rotate @s ~ 0
function rpg:whisperer/anim/tick
execute if predicate rpg:whisperer/ambient run playsound rpg:whisperer.idle hostile @a[distance=..16] ~ ~ ~ 1 1
