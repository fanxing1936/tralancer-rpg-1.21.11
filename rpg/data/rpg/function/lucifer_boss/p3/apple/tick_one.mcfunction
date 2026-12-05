execute if entity @e[type=minecraft:player,gamemode=!spectator,gamemode=!creative,distance=..2.2] run return run function rpg:lucifer_boss/p3/apple/pickup
scoreboard players remove @s rpg_lub_t 1
execute if score @s rpg_lub_t matches ..0 run function rpg:lucifer_boss/p3/apple/rot
