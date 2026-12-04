scoreboard players operation @s rpg_bg_cd_usurper = #now rpg_bg
scoreboard players add @s rpg_bg_cd_usurper 24000
execute unless entity @s[tag=rpg.bg.unfin.usurper] run scoreboard players add @s rpg_bg_unfin 8
tag @s add rpg.bg.unfin.usurper
