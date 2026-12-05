scoreboard players set #had_player rpg_lub 1
tag @s add rpg.lub.part
execute unless entity @s[tag=rpg.lub.part_init] run scoreboard players set @s rpg_lub_dead 0
execute unless entity @s[tag=rpg.lub.part_init] run scoreboard players operation @s rpg_lub_dd0 = @s rpg_lub_dd
tag @s add rpg.lub.part_init
