scoreboard players operation @s rpg_bg_cd_michael = #now rpg_bg
scoreboard players add @s rpg_bg_cd_michael 24000
execute unless entity @s[tag=rpg.bg.unfin.michael] run scoreboard players add @s rpg_bg_unfin 16
tag @s add rpg.bg.unfin.michael
execute if entity @s[tag=rpg.bg.mic_feather] run function rpg:bossgen/michael/return_feather
