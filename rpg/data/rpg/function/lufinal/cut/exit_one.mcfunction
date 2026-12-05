spectate
execute if entity @s[tag=!rpg.luf.gm_a,tag=!rpg.luf.gm_c] run gamemode survival @s
execute if entity @s[tag=rpg.luf.gm_a] run gamemode adventure @s
execute if entity @s[tag=rpg.luf.gm_c] run gamemode creative @s
scoreboard players operation #me rpg_lufinal = @s rpg_luf_pid
execute as @e[type=minecraft:marker,tag=rpg.luf.back] if score @s rpg_luf_pid = #me rpg_lufinal run tag @s add rpg.luf.mine
tp @s @e[type=minecraft:marker,tag=rpg.luf.mine,limit=1]
tag @e[tag=rpg.luf.mine] remove rpg.luf.mine
tag @s remove rpg.luf.cut
tag @s remove rpg.luf.gm_a
tag @s remove rpg.luf.gm_c
title @s clear
