scoreboard players remove @s rpg_lub_t 1
execute if score @s rpg_lub_t matches 1.. run return 0
# 落地砸地（r=4, 10 伤, 击飞）
scoreboard players operation #lid rpg_lub = @s rpg_lub_id
execute as @e[tag=rpg.lub.l_rig] if score @s rpg_lub_id = #lid rpg_lub at @s run function rpg:leaper/anim/slam
execute store result storage rpg:lub_m m.x int 1 run data get entity @s Pos[0] 1
execute store result storage rpg:lub_m m.z int 1 run data get entity @s Pos[2] 1
function rpg:lufinal/fx/leaper/slam with storage rpg:lub_m m
execute as @e[tag=rpg.unit.f,distance=..4] at @s run function rpg:lucifer_boss/p2/leaper/hit
