execute as @e[tag=rpg.bg.fx] at @s run function rpg:bossgen_fx/fx/tick
execute unless entity @e[tag=rpg.bg.fx,limit=1] run scoreboard players set #on rpg_bg_life 0
