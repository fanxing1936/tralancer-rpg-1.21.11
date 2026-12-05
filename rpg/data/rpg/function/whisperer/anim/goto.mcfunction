scoreboard players operation #nx rpg_lwh = @s rpg_lwh_nx
scoreboard players set @s rpg_lwh_nx -1
execute if score #nx rpg_lwh matches 0 run return run function rpg:whisperer/anim/enter/idle
execute if score #nx rpg_lwh matches 1 run return run function rpg:whisperer/anim/enter/walk
execute if score #nx rpg_lwh matches 2 run return run function rpg:whisperer/anim/enter/attack
execute if score #nx rpg_lwh matches 3 run return run function rpg:whisperer/anim/enter/teleport
execute if score #nx rpg_lwh matches 4 run return run function rpg:whisperer/anim/enter/vines
