scoreboard players set @s rpg_lub_st 0
scoreboard players set @s rpg_lub_sk 0
scoreboard players set @s rpg_lub_t 0
data merge entity @s {NoAI:0b,Invulnerable:0b}
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:satan_heart/anim/walk
