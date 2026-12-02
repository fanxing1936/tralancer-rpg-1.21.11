# 弓弩：主手的攻击伤害是空手 1 点，换成一支满弓箭的量（长弓 7 + 力量每级 2；劲弩 9）
execute store result score #pw rpg_art run data get entity @s SelectedItem.components."minecraft:enchantments"."minecraft:power"
scoreboard players set #base rpg_art 70
execute if score @s rpg_art_cls matches 7 run scoreboard players set #base rpg_art 90
scoreboard players operation #pw rpg_art *= #20 rpg_art
scoreboard players operation #base rpg_art += #pw rpg_art
