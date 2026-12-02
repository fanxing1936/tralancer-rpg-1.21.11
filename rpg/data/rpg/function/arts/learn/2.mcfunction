execute if score @s rpg_au2 matches 4.. run return run function rpg:arts/say {m:"短刀的五招都已解锁"}
execute unless score @s rpg_sp matches 1.. run return run function rpg:arts/say {m:"技能点不够"}
scoreboard players remove @s rpg_sp 1
scoreboard players add @s rpg_au2 1
playsound minecraft:block.enchantment_table.use player @s ~ ~ ~ 1 1.2
execute if score @s rpg_au2 matches 1 run function rpg:arts/say {m:"短刀解锁「乱刃」"}
execute if score @s rpg_au2 matches 2 run function rpg:arts/say {m:"短刀解锁「割腱」"}
execute if score @s rpg_au2 matches 3 run function rpg:arts/say {m:"短刀解锁「刃舞」"}
execute if score @s rpg_au2 matches 4 run function rpg:arts/say {m:"短刀解锁「飞刀」"}
