execute store result storage rpg:lub_m m.x int 1 run data get entity @s Pos[0] 1
execute store result storage rpg:lub_m m.z int 1 run data get entity @s Pos[2] 1
function rpg:lufinal/fx/truth/pop with storage rpg:lub_m m
scoreboard players operation #cid rpg_lub = @s rpg_lub_id
execute as @e[tag=rpg.lub.c_rig] if score @s rpg_lub_id = #cid rpg_lub run function rpg:lucifer_boss/clear_unit
tp @s ~ -256 ~
kill @s
