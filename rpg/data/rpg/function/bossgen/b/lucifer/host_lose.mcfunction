scoreboard players operation @s rpg_bg_cd_lucifer = #now rpg_bg
scoreboard players add @s rpg_bg_cd_lucifer 24000
execute unless entity @s[tag=rpg.bg.unfin.lucifer] run scoreboard players add @s rpg_bg_unfin 32
tag @s add rpg.bg.unfin.lucifer
tag @s remove rpg.bg.luc_sacrifice
