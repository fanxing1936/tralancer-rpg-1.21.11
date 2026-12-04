scoreboard players operation @s rpg_bg_cd_pope = #now rpg_bg
scoreboard players add @s rpg_bg_cd_pope 24000
execute unless entity @s[tag=rpg.bg.unfin.pope] run scoreboard players add @s rpg_bg_unfin 4
tag @s add rpg.bg.unfin.pope
execute if entity @e[type=minecraft:marker,tag=rpg.bg.cathedral.exit] at @e[type=minecraft:marker,tag=rpg.bg.cathedral.exit,limit=1] run tp @s ~ ~ ~
execute unless entity @e[type=minecraft:marker,tag=rpg.bg.cathedral.exit] at @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] run tp @s ~ ~1 ~24
