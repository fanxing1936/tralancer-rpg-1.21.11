scoreboard players remove @s rpg_lub_t 1
scoreboard players operation #m rpg_lub = @s rpg_lub_t
scoreboard players set #k rpg_lub 20
scoreboard players operation #m rpg_lub %= #k rpg_lub
execute if score #m rpg_lub matches 0 as @e[tag=rpg.unit.f,distance=..3] run function rpg:lucifer_boss/p2/cloud/hit
execute if score @s rpg_lub_t matches ..0 run kill @s
