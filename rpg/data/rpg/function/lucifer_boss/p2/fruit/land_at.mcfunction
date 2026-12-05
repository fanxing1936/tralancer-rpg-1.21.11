execute store result storage rpg:lub_m m.x int 1 run data get entity @s Pos[0] 1
execute store result storage rpg:lub_m m.z int 1 run data get entity @s Pos[2] 1
execute store result storage rpg:lub_m m.lord int 1 run scoreboard players get #ripe_lord rpg_lub
function rpg:lufinal/fruit/drop with storage rpg:lub_m m
scoreboard players set #borrow_pct rpg_lub 100
scoreboard players operation #pick_lord rpg_lub = #ripe_lord rpg_lub
execute as @e[type=minecraft:vindicator,tag=rpg.lub,limit=1] run function rpg:lucifer_boss/borrow/dispatch_p2
scoreboard players set #borrow_pct rpg_lub 0
