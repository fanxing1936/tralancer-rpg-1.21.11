execute if score #ms_picked rpg_bg matches 1 run return 0
execute if score @s rpg_bg_cd_michael > #now rpg_bg run return 0
function rpg:bossgen/michael/check_scent
execute if score #scent rpg_bg matches 0 run return 0
execute unless predicate {condition:"minecraft:random_chance",chance:0.3} run return 0
scoreboard players set #ms_picked rpg_bg 1
scoreboard players set #req_via rpg_bg 2
scoreboard players set #req_lair rpg_bg 0
scoreboard players set #req_item rpg_bg 0
scoreboard players set #req_fxn rpg_bg 1
function rpg:bossgen/b/michael/request
