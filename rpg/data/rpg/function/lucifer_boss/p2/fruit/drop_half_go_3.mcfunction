execute store result storage rpg:lub_m m.x int 1 run data get entity @s Pos[0] 1
execute store result storage rpg:lub_m m.z int 1 run data get entity @s Pos[2] 1
data modify storage rpg:lub_m m.lord set value 3
function rpg:lufinal/fruit/drop with storage rpg:lub_m m
scoreboard players set #pick_lord rpg_lub 3
execute as @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run function rpg:lucifer_boss/borrow/dispatch_p2
