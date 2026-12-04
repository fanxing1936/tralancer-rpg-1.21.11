scoreboard players operation @s rpg_bg_cd_saul = #now rpg_bg
scoreboard players add @s rpg_bg_cd_saul 12000
execute unless entity @s[tag=rpg.bg.unfin.saul] run scoreboard players add @s rpg_bg_unfin 1
tag @s add rpg.bg.unfin.saul
