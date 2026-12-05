execute unless entity @e[tag=rpg.lub.mite] run return run function rpg:lucifer_boss/p4/charge/start
scoreboard players set @s rpg_lub_st 1
scoreboard players set @s rpg_lub_sk 44
scoreboard players set @s rpg_lub_t 0
data merge entity @s {NoAI:1b}
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:eschaton/anim/endermite_feast
execute as @e[tag=rpg.lub.mite] at @s run function rpg:lufinal/fx/mites/link
