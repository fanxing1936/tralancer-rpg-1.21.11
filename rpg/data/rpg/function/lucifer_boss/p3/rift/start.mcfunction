execute store result score #ns rpg_lub if entity @e[tag=rpg.lub.unit]
execute store result score #nm rpg_lub if entity @e[tag=rpg.lub.mite]
execute if score #ns rpg_lub matches 4.. if score #nm rpg_lub matches 10.. run return run function rpg:lucifer_boss/p3/corrupt/start
scoreboard players set @s rpg_lub_st 1
scoreboard players set @s rpg_lub_sk 32
scoreboard players set @s rpg_lub_t 0
data merge entity @s {NoAI:1b}
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:satan_heart/anim/burrow
