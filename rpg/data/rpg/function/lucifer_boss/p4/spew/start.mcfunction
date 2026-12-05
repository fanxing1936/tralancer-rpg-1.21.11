scoreboard players set @s rpg_lub_st 1
scoreboard players set @s rpg_lub_sk 42
scoreboard players set @s rpg_lub_t 0
data merge entity @s {NoAI:1b}
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:eschaton/anim/void_spew
