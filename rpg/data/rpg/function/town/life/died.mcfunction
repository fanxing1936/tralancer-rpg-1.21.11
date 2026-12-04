scoreboard players set @s rpg_tl_dc 0
execute if score @s rpg_ob matches 100 if entity @s[tag=!rpg.gd.t.death] run tag @s add rpg.gd.just_died
execute if entity @s[tag=rpg.gd.was_full,tag=rpg.taint.full] run tag @s remove rpg.gd.was_full
execute if entity @s[tag=rpg.gd.was_full] if entity @e[type=minecraft:vindicator,tag=rpg.advent,distance=..48] run tag @s remove rpg.gd.was_full
execute unless entity @s[tag=rpg.tl.holy] run return 0
execute store result storage rpg:town k.id int 1 run scoreboard players get @s rpg_fg_id
execute as @e[type=minecraft:item,distance=..6] run function rpg:town/life/keep with storage rpg:town k
tag @s add rpg.tl.kept
