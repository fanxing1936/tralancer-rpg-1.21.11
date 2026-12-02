execute if score @s rpg_au7 matches 4.. run return run function rpg:arts/say {m:"劲弩的五招都已解锁"}
execute unless score @s rpg_sp matches 1.. run return run function rpg:arts/say {m:"技能点不够"}
scoreboard players remove @s rpg_sp 1
scoreboard players add @s rpg_au7 1
playsound minecraft:block.enchantment_table.use player @s ~ ~ ~ 1 1.2
execute if score @s rpg_au7 matches 1 run function rpg:arts/say {m:"劲弩解锁「连弩」"}
execute if score @s rpg_au7 matches 2 run function rpg:arts/say {m:"劲弩解锁「钉矢」"}
execute if score @s rpg_au7 matches 3 run function rpg:arts/say {m:"劲弩解锁「爆裂矢」"}
execute if score @s rpg_au7 matches 4 run function rpg:arts/say {m:"劲弩解锁「狙矢」"}
