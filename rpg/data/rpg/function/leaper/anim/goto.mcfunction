scoreboard players operation #nx rpg_llp = @s rpg_llp_nx
scoreboard players set @s rpg_llp_nx -1
execute if score #nx rpg_llp matches 0 run return run function rpg:leaper/anim/enter/idle
execute if score #nx rpg_llp matches 1 run return run function rpg:leaper/anim/enter/walk
execute if score #nx rpg_llp matches 2 run return run function rpg:leaper/anim/enter/attack
execute if score #nx rpg_llp matches 3 run return run function rpg:leaper/anim/enter/charge
execute if score #nx rpg_llp matches 4 run return run function rpg:leaper/anim/enter/slam
execute if score #nx rpg_llp matches 5 run return run function rpg:leaper/anim/enter/leap
