scoreboard players remove @s rpg_lub_t 1
scoreboard players operation #m rpg_lub = @s rpg_lub_t
scoreboard players set #k rpg_lub 5
scoreboard players operation #m rpg_lub %= #k rpg_lub
execute if score #m rpg_lub matches 0 as @e[type=minecraft:player,gamemode=!spectator,gamemode=!creative,distance=..2.5,tag=!rpg.lub.sanct] run scoreboard players set @s rpg_lub_vm 60
execute if score @s rpg_lub_t matches ..0 run function rpg:lucifer_boss/puddle/clear_one
