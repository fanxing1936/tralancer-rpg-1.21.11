# 是不是自然生成的怪（as 它）：返回 1 / 0
execute if data entity @s CustomName run return 0
execute if data entity @s {NoAI:1b} run return 0
execute store result score #nt rpg_bc run data get entity @s Tags
execute if entity @s[tag=rpg.drop_policy.v1] run scoreboard players remove #nt rpg_bc 1
execute if entity @s[tag=rpg.ow.s] run scoreboard players remove #nt rpg_bc 1
execute if entity @s[tag=rpg.ow.deep] run scoreboard players remove #nt rpg_bc 1
execute if entity @s[tag=rpg.ow.lv3] run scoreboard players remove #nt rpg_bc 1
execute if entity @s[tag=rpg.ow.lv4] run scoreboard players remove #nt rpg_bc 1
execute if entity @s[tag=rpg.ow.lv5] run scoreboard players remove #nt rpg_bc 1
execute if entity @s[tag=rpg.pl.s] run scoreboard players remove #nt rpg_bc 1
execute if entity @s[tag=rpg.pl.z1] run scoreboard players remove #nt rpg_bc 1
execute if entity @s[tag=rpg.pl.z2] run scoreboard players remove #nt rpg_bc 1
execute if entity @s[tag=rpg.pl.z3] run scoreboard players remove #nt rpg_bc 1
execute if entity @s[tag=rpg.ow.weak] run scoreboard players remove #nt rpg_bc 1
execute if entity @s[tag=rpg.el.seen] run scoreboard players remove #nt rpg_bc 1
execute if score #nt rpg_bc matches 1.. run return 0
return 1
