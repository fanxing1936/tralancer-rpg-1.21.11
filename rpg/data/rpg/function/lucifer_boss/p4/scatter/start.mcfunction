execute store result score #nm rpg_lub if entity @e[tag=rpg.lub.mite]
execute if score #nm rpg_lub matches 10.. run return run function rpg:lucifer_boss/p4/spew/start
scoreboard players set @s rpg_lub_st 1
scoreboard players set @s rpg_lub_sk 43
scoreboard players set @s rpg_lub_t 0
data merge entity @s {NoAI:1b}
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:eschaton/anim/endermite_scatter
function rpg:lufinal/fx/mites/scatter
