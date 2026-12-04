execute if score #st_saul rpg_bg matches 1.. run return 0
execute if score @s rpg_bg_cd_saul > #now rpg_bg run return 0
execute unless predicate {condition:"minecraft:random_chance",chance:0.02} run return 0
scoreboard players set #req_via rpg_bg 1
scoreboard players set #req_lair rpg_bg 0
scoreboard players set #req_item rpg_bg 0
function rpg:bossgen/b/saul/request
