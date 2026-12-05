scoreboard players set @s rpg_lub_st 1
scoreboard players set @s rpg_lub_sk 31
scoreboard players set @s rpg_lub_t 0
scoreboard players set @s rpg_lub_mc 50
data merge entity @s {NoAI:1b}
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:satan_heart/anim/pounce
execute as @e[tag=rpg.unit.f,distance=..8,limit=1,sort=nearest] run function rpg:lucifer_boss/p3/pounce/warn_tgt
