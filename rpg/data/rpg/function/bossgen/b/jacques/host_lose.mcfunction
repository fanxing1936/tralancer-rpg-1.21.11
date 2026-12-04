scoreboard players operation @s rpg_bg_cd_jacques = #now rpg_bg
scoreboard players add @s rpg_bg_cd_jacques 24000
execute unless entity @s[tag=rpg.bg.unfin.jacques] run scoreboard players add @s rpg_bg_unfin 2
tag @s add rpg.bg.unfin.jacques
function rpg:bossgen/heresy/add_2
