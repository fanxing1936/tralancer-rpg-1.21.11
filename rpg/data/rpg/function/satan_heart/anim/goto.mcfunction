scoreboard players operation #nx rpg_lsh = @s rpg_lsh_nx
scoreboard players set @s rpg_lsh_nx -1
execute if score #nx rpg_lsh matches 0 run return run function rpg:satan_heart/anim/enter/idle
execute if score #nx rpg_lsh matches 1 run return run function rpg:satan_heart/anim/enter/walk
execute if score #nx rpg_lsh matches 2 run return run function rpg:satan_heart/anim/enter/pounce
execute if score #nx rpg_lsh matches 3 run return run function rpg:satan_heart/anim/enter/burrow
execute if score #nx rpg_lsh matches 4 run return run function rpg:satan_heart/anim/enter/emerge
execute if score #nx rpg_lsh matches 5 run return run function rpg:satan_heart/anim/enter/stagger
